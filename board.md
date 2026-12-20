# AdeptBT board versions

Owner for **board letter** releases (**A**, **A1**, …). Do **not** use **B** for AdeptBT — that letter is reserved for a future board, not the active A1 line. PCB fab rev (`x.y.z` in `hardware/adeptbt.kicad_pcb`) moves under a letter until the next letter ships. Package files use `adeptbt-<letter>-<NNN>-…` under `hardware/gerbers/<Letter>/` (and matching `docs/<Letter>/` BOM copies). Put **SHIP** next to the PCB rev that was actually ordered.

| Board | Role | PCB rev | Git | JLCPCB package |
| --- | --- | --- | --- | --- |
| **A** | Base credit-card multipurpose controller — **on hold** | **3.96** | branch `main`, tag `A` | [`hardware/gerbers/A/adeptbt-a-396-JLCPCB.zip`](hardware/gerbers/A/adeptbt-a-396-JLCPCB.zip) |
| **A1** (A-dio) | Limit-switch-friendly digital + analog plugs — **active**; may ship instead of A | **3.99** | branch `A-dio`, tag `A1` | [`hardware/gerbers/A1/adeptbt-a1-399-JLCPCB.zip`](hardware/gerbers/A1/adeptbt-a1-399-JLCPCB.zip) |

## Board A (on hold)

Credit-card form factor (~85.6 × 54 mm). Shared motion + I/O controller for projects (nRF52840 / Raytac MDBT50Q-1MV2, dual TMC2209, dual low-side outs, USB-C, LiPo, VIN).

Frozen on `main` at PCB **3.96** while A1 is the active line. Do not treat A as the next order unless the hold is lifted.

- Spec: [`docs/DESIGN.md`](docs/DESIGN.md), [`docs/NETLIST.md`](docs/NETLIST.md)
- PCBA: [`docs/JLCPCB_BOM.md`](docs/JLCPCB_BOM.md)
- Intent: [`memory/board-intent.md`](memory/board-intent.md)
- Working tree: `git checkout main` (or a worktree)
- Packages: `hardware/gerbers/A/adeptbt-a-<NNN>-…` / `docs/A/`

**J_USB1** (`C3020560`): manual tick on JLCPCB matching (Assembly Difficulty High). Do not chase BOM strings to force auto-check.

## Board A1 (A-dio) — active

Same form factor as A. Goal: digital I/O as **four 1×2** headers (Dn + GND) so a 2-pin plug works for a limit switch (sink to GND) or a load to GND. If that layout works, **A1 may ship instead of A**.

A1 PCB revs **continue after A’s 3.96** (3.97, 3.98, …). Silk uses `AdeptBT A1.<NNN>` (e.g. `A1.397`). Do not start a separate 3.10x series for A1, and do not call this board **B**.

- Working tree: stay on branch `A-dio` (current folder)
- Starts from `hardware/snapshots/pre-pour-3.80.kicad_pcb`; poured A snap: `hardware/snapshots/poured-3.96-before-A-dio.kicad_pcb`
- Packages: `hardware/gerbers/A1/adeptbt-a1-<NNN>-…` / `docs/A1/`
- Poured GND at **3.99**. Last ordered package remains **3.98 SHIP** ([`hardware/gerbers/A1/adeptbt-a1-398-JLCPCB.zip`](hardware/gerbers/A1/adeptbt-a1-398-JLCPCB.zip)). Mark **SHIP** on the ordered rev.

## How to add a board letter

1. Freeze the PCB rev you are shipping.
2. Add a row to the table above (letter, role, rev, git pointer, package path under `hardware/gerbers/<Letter>/`).
3. `git tag <Letter>` on the commit that owns that freeze; push the tag.
4. Do not reuse **B** until that future board is intentionally started.
