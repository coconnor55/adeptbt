# AdeptBT board versions

Owner for **board letter** releases (A, B, …). PCB fab rev (`x.y.z` in `hardware/adeptbt.kicad_pcb`) is separate and can move under a letter until the next letter ships. Put **SHIP** next to the PCB rev that was actually ordered.

| Board | Role | PCB rev | Git | JLCPCB package |
| --- | --- | --- | --- | --- |
| **A** | Base credit-card multipurpose controller — **on hold** | **3.96** | branch `main`, tag `A` | [`hardware/gerbers/adeptbt-396-JLCPCB.zip`](hardware/gerbers/adeptbt-396-JLCPCB.zip) |
| **A-dio** (A1) | Limit-switch-friendly digital headers — **active**; may ship instead of A | **3.100** (pre-pour; signal FR after J_DG) | branch `A-dio` | (none yet) |

## Board A (on hold)

Credit-card form factor (~85.6 × 54 mm). Shared motion + I/O controller for projects (nRF52840 / Raytac MDBT50Q-1MV2, dual TMC2209, dual low-side outs, USB-C, LiPo, VIN).

Frozen on `main` at PCB **3.96** while A-dio is the active line. Do not treat A as the next order unless the hold is lifted.

- Spec: [`docs/DESIGN.md`](docs/DESIGN.md), [`docs/NETLIST.md`](docs/NETLIST.md)
- PCBA: [`docs/JLCPCB_BOM.md`](docs/JLCPCB_BOM.md)
- Intent: [`memory/board-intent.md`](memory/board-intent.md)
- Working tree: `git checkout main` (or a worktree)

**J_USB1** (`C3020560`): manual tick on JLCPCB matching (Assembly Difficulty High). Do not chase BOM strings to force auto-check.

## Board A-dio (A1) — active

Same form factor as A. Goal: digital I/O as **four 1×2** headers (Dn + GND) so a 2-pin plug works for a limit switch (sink to GND) or a load to GND. If that layout works, **A-dio may ship instead of A**.

- Working tree: stay on branch `A-dio` (current folder)
- Starts from `hardware/snapshots/pre-pour-3.80.kicad_pcb`; poured A snap: `hardware/snapshots/poured-3.96-before-A-dio.kicad_pcb`
- Next: hand leftovers (power/coils + `STEP1_STEP`), pour GND, DRC clean, then JLCPCB package; mark **SHIP** on the rev that is ordered

## How to add a board letter

1. Freeze the PCB rev you are shipping.
2. Add a row to the table above (letter, role, rev, git pointer, package path).
3. `git tag <Letter>` on the commit that owns that freeze; push the tag.
