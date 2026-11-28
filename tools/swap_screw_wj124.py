#!/usr/bin/env python3
"""Swap J_STEP1/2 + J_PWR1 TE SMD → WJ124 THT (C69810). Keep position, angle, pad nets.

Must run with KiCad's Python:

  /Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3 \\
    tools/swap_screw_wj124.py
"""

from __future__ import annotations

from pathlib import Path

import pcbnew

ROOT = Path(__file__).resolve().parents[1]
PCB = ROOT / "hardware" / "adeptbt.kicad_pcb"
PRETTY = ROOT / "hardware" / "libs" / "AdeptBT.pretty"
MOD = "WJ124-3.81-06P_THT"
REFS = ("J_STEP1", "J_STEP2", "J_PWR1")


def main() -> None:
    board = pcbnew.LoadBoard(str(PCB))
    by_ref = {fp.GetReference(): fp for fp in board.GetFootprints()}
    for ref in REFS:
        old = by_ref.get(ref)
        if old is None:
            raise SystemExit(f"swap_screw_wj124: missing {ref}")
        nets = {pad.GetNumber(): pad.GetNet() for pad in old.Pads()}
        pos = old.GetPosition()
        orient = old.GetOrientation()
        path = old.GetPath()
        sheetname = old.GetSheetname()
        sheetfile = old.GetSheetfile()
        board.Remove(old)

        new = pcbnew.FootprintLoad(str(PRETTY), MOD)
        if new is None:
            raise SystemExit(f"swap_screw_wj124: FootprintLoad failed for {MOD}")
        new.SetReference(ref)
        new.SetValue("WJ124-3.81-06P")
        new.SetPosition(pos)
        new.SetOrientation(orient)
        new.SetPath(path)
        if hasattr(new, "SetSheetname"):
            new.SetSheetname(sheetname)
        if hasattr(new, "SetSheetfile"):
            new.SetSheetfile(sheetfile)
        for pad in new.Pads():
            n = nets.get(pad.GetNumber())
            if n is not None:
                pad.SetNet(n)
        board.Add(new)
        print(
            f"{ref}: {pos.x/1e6:.3f},{pos.y/1e6:.3f} deg={orient.AsDegrees():.1f} "
            f"nets={ {k: nets[k].GetNetname() for k in sorted(nets, key=int)} }"
        )

    board.Save(str(PCB))
    print(f"saved {PCB}")


if __name__ == "__main__":
    main()
