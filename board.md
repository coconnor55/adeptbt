# AdeptBT board versions

Owner for **board letter** releases (A, B, …). PCB fab rev (`x.y.z` in `hardware/adeptbt.kicad_pcb`) is separate and can move under a letter until the next letter ships. Put **SHIP** next to the PCB rev that was actually ordered.

| Board | Role | PCB rev | Git tag | JLCPCB package |
| --- | --- | --- | --- | --- |
| **A** | Base credit-card multipurpose controller | **3.96** (main) / **3.97** pre-pour on `A-dio` | `A` | [`hardware/gerbers/adeptbt-396-JLCPCB.zip`](hardware/gerbers/adeptbt-396-JLCPCB.zip) |

## Board A

Credit-card form factor (~85.6 × 54 mm). Shared motion + I/O controller for projects (nRF52840 / Raytac MDBT50Q-1MV2, dual TMC2209, dual low-side outs, USB-C, LiPo, VIN).

- Spec: [`docs/DESIGN.md`](docs/DESIGN.md), [`docs/NETLIST.md`](docs/NETLIST.md)
- PCBA: [`docs/JLCPCB_BOM.md`](docs/JLCPCB_BOM.md)
- Intent: [`memory/board-intent.md`](memory/board-intent.md)

**J_USB1** (`C3020560`): manual tick on JLCPCB matching (Assembly Difficulty High). Do not chase BOM strings to force auto-check.

## How to add a board letter

1. Freeze the PCB rev you are shipping.
2. Add a row to the table above (letter, role, rev, tag, package path).
3. `git tag <Letter>` on the commit that owns that freeze; push the tag.
