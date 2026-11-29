#!/usr/bin/env python3
"""Generate JLCPCB CPL from the PCB.

Coordinate frame (one only)
---------------------------
Same as KiCad sheet / Gerber plot when drill/place origin is off:
  Mid X = footprint X (mm)
  Mid Y = -footprint Y (mm)

Do not subtract BOARD_OX/BOARD_OY. Do not rewrite to board-local positives.
BOARD_OX/OY place the outline on A4; they are not a second fab frame.

Mid uses the KiCad footprint origin (same as File → Fabrication Outputs →
Component Placement). Do not substitute pad-bbox center — JLCPCB aligns
EasyEDA models to that origin; pad-center shifts headers/ICs off pads.

Stable conversion to JLCPCB (only these steps)
----------------------------------------------
1. Columns: Designator, Mid X, Mid Y, Layer, Rotation (Top/Bottom).
2. Mid = KiCad footprint position in the sheet/Gerber frame.
3. Rotation = KiCad orientation + docs/jlcpcb_cpl_corrections.csv
   (preview-proven rules only).

Owner corrections: docs/jlcpcb_cpl_corrections.csv
"""

from __future__ import annotations

import argparse
import csv
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from board_geom import BOARD_H, BOARD_OX, BOARD_OY, BOARD_W  # noqa: E402

PCB = ROOT / "hardware" / "adeptbt.kicad_pcb"
BOM = ROOT / "docs" / "JLCPCB_ASSEMBLY_BOM.csv"
CORR = ROOT / "docs" / "jlcpcb_cpl_corrections.csv"
OUTS = [
    ROOT / "docs" / "JLCPCB_CPL.csv",
    ROOT / "hardware" / "exports" / "adeptbt_cpl.csv",
    ROOT / "hardware" / "gerbers" / "JLCPCB_CPL.csv",
]

_SLACK = 5.0


def load_bom_refs(path: Path) -> set[str]:
    refs: set[str] = set()
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            for d in row["Designator"].split(","):
                d = d.strip().strip('"')
                if d and not d.startswith("SHUNT"):
                    refs.add(d)
    return refs


def load_corrections(path: Path) -> list[tuple[str, re.Pattern[str] | str, int, float, float]]:
    rules: list[tuple[str, re.Pattern[str] | str, int, float, float]] = []
    with path.open(newline="") as f:
        lines = [ln for ln in f.read().splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    reader = csv.DictReader(lines)
    for row in reader:
        kind = row["Kind"].strip().lower()
        pat = row["Pattern"].strip()
        rot = int(float(row["Rotation"].strip()))
        ox = float(row["Offset X"].strip() or 0)
        oy = float(row["Offset Y"].strip() or 0)
        if kind == "footprint":
            rules.append((kind, re.compile(pat), rot, ox, oy))
        elif kind in ("reference", "lcsc"):
            rules.append((kind, pat, rot, ox, oy))
        else:
            raise SystemExit(f"unknown correction kind {kind!r}")
    return rules


def match_correction(
    rules: list[tuple[str, re.Pattern[str] | str, int, float, float]],
    ref: str,
    fp_name: str,
    lcsc: str,
) -> tuple[int, float, float]:
    for kind, pat, rot, ox, oy in rules:
        if kind == "lcsc" and isinstance(pat, str) and pat.upper() == lcsc.upper():
            return rot, ox, oy
    for kind, pat, rot, ox, oy in rules:
        if kind == "reference" and isinstance(pat, str) and pat == ref:
            return rot, ox, oy
    best = (0, 0.0, 0.0)
    best_len = -1
    for kind, pat, rot, ox, oy in rules:
        if kind != "footprint" or not isinstance(pat, re.Pattern):
            continue
        m = pat.search(fp_name)
        if m and len(m.group(0)) > best_len:
            best = (rot, ox, oy)
            best_len = len(m.group(0))
    return best


def norm_deg(a: float) -> float:
    while a > 180:
        a -= 360
    while a <= -180:
        a += 360
    return a


def assert_sheet_frame(ref: str, mid_x: float, mid_y: float) -> None:
    x0, x1 = BOARD_OX - _SLACK, BOARD_OX + BOARD_W + _SLACK
    y_lo = -(BOARD_OY + BOARD_H) - _SLACK
    y_hi = -BOARD_OY + _SLACK
    if not (x0 <= mid_x <= x1 and y_lo <= mid_y <= y_hi):
        raise SystemExit(
            f"{ref}: Mid ({mid_x:.3f},{mid_y:.3f}) outside sheet/Gerber frame "
            f"X[{x0:.1f},{x1:.1f}] Y[{y_lo:.1f},{y_hi:.1f}]. "
            f"Do not subtract BOARD_OX/OY; keep KiCad sheet coordinates."
        )
    if 0 <= mid_x <= BOARD_W + _SLACK and 0 <= mid_y <= BOARD_H + _SLACK:
        raise SystemExit(
            f"{ref}: Mid ({mid_x:.3f},{mid_y:.3f}) looks board-local. "
            f"CPL must stay in sheet/Gerber coordinates."
        )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pcb", type=Path, default=PCB)
    ap.add_argument("--bom", type=Path, default=BOM)
    ap.add_argument("--corrections", type=Path, default=CORR)
    ap.add_argument("--stdout", action="store_true")
    args = ap.parse_args()

    try:
        import pcbnew
    except ImportError:
        print("pcbnew required (KiCad Python)", file=sys.stderr)
        return 1

    bom_refs = load_bom_refs(args.bom)
    rules = load_corrections(args.corrections)
    board = pcbnew.LoadBoard(str(args.pcb))

    rows: list[tuple[str, float, float, str, float]] = []
    for fp in board.GetFootprints():
        ref = fp.GetReference()
        if ref not in bom_refs:
            continue

        p = fp.GetPosition()
        fx, fy = pcbnew.ToMM(p.x), pcbnew.ToMM(p.y)

        fp_name = fp.GetFPIDAsString().split(":")[-1]
        lcsc = ""
        for fname in ("LCSC Part", "LCSC", "JLCPCB"):
            try:
                f = fp.GetFieldByName(fname)
                if f and f.GetText():
                    lcsc = f.GetText().strip()
                    break
            except Exception:
                pass

        krot = fp.GetOrientation().AsDegrees()
        dang, ox, oy = match_correction(rules, ref, fp_name, lcsc)
        th = math.radians(krot)
        c, s = math.cos(th), math.sin(th)
        bx = fx + ox * c + oy * s
        by = fy - ox * s + oy * c
        cpl_rot = norm_deg(krot + dang)
        layer = "Bottom" if fp.IsFlipped() else "Top"
        mid_x, mid_y = bx, -by
        assert_sheet_frame(ref, mid_x, mid_y)
        rows.append((ref, mid_x, mid_y, layer, cpl_rot))

    rows.sort(key=lambda r: r[0])
    text = "Designator,Mid X,Mid Y,Layer,Rotation\n"
    for ref, x, y, layer, rot in rows:
        text += f"{ref},{x:.4f}mm,{y:.4f}mm,{layer},{rot:g}\n"

    if args.stdout:
        sys.stdout.write(text)
    else:
        for out in OUTS:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(text)
            print(f"wrote {out} ({len(rows)} rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
