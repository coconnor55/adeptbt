# Lessons

## 2026-11-22 — GerbView copper pile vs silk

When GerbView shows pads piled near the origin but silk refs span the board, re-export Gerbers from the current PCB with `kicad-cli` before changing placement. Stale copper Gerbers can use local footprint coords only.

## 2026-11-22 — check_silk false clean

If `check_silk.py` reports clean while GerbView shows text on pads or silk past Edge.Cuts, the checker is incomplete. Require text×pads, text×F.SilkS/F.Fab, and footprint silk/fab off-board — not text×text alone. Parse both single-line and multiline KiCad pad/fp_line forms or solids stay at 0.

## 2026-11-22 — USB edge vs label rule

GCT USB4105 footprint marks **PCB Edge** at local y=3.1. Placing origin there hangs **F.Fab** (and looks like silk) past Edge.Cuts. Do not allowlist `J_USB` overhang — require F.SilkS, F.Fab, and **pads** on-board. Put the `J_USB` label on the board side (right of pads) as `gr_text`; hide the footprint ref. Case catch can still meet the shell at the left edge without copper/fab past the cut.

## 2026-11-22 — footprint layer bbox regex

When parsing KiCad `fp_rect`/`fp_line`, take the layer tag from the **same** graphic only (split per object). A `[\s\S]*?\(layer "F.Fab"\)` from the first rect can latch onto a later rect's layer and attribute F.CrtYd extents to F.Fab.

## 2026-11-23 — silk clean ≠ body clear

`check_silk.py` must fail on courtyard/body overlap (not silk text alone). Zone the board (power / MCU / steppers) before packing discretes. U1 antenna tip belongs on the board edge so the power area is not crushed into the leftover strip.

## 2026-11-23 — TE courtyard owns the edge strip

J_STEP1/2 F.CrtYd spans ~x 60–84 and ~10 mm in from the long edge. Do not place headers, electros, or pin silk in that band. Keep AN/DG west of x≈60 and keep bottom-row parts above the STEP2 silk line (~y 42).

## 2026-11-23 — 1 mm outline clear + screw squares

`BODY_CLEAR_MM` keep-away uses F.Fab (edge TE: F.SilkS), not F.CrtYd. Mounting holes need an explicit 6×6 mm F.SilkS square keepout — the hole courtyard circle is not parsed as a body. On this density, put AN/DG pin silk east of the headers so the power island stays free; JP_VM must be vertical on the south edge — there is no 1 mm horizontal slot between DG and STEP2.

## 2026-11-23 — F.Fab is not ink; USB Edge at +Y

`F.Fab` is assembly outline (not silkscreen). `F.SilkS` is the printed ink. On GCT USB4105, "PCB Edge" is local +Y; at board angle 90° that edge faces left — do not rotate to 180° to "fix" Fab. When silk looks clear but U6 still collides with DG, check F.CrtYd vs neighbor F.Fab, not Fab×Fab alone.

## 2026-11-23 — JST BAT needs plug approach room

Do not park `J_BAT` under the STEP1 x-band mid-board. Put it east of the barrel and west of STEP1 with the PH mating face open (ang 0 → south) so the cable can seat.

## 2026-11-23 — pcbnew owns the board file

When the board has been laid out in pcbnew, do not run `tools/gen_adeptbt_pcb.py` — it rewrites `hardware/adeptbt.kicad_pcb` and GerbView shows the generator floorplan. Keep placement in the `.kicad_pcb` file; re-export Gerbers from that file only.

## 2026-11-23 — append footprints at board end only

Footprint `.kicad_mod` files contain `(embedded_fonts no)`. When splicing parts into a `.kicad_pcb`, insert before the **last** board-level `(embedded_fonts no)`, never the first match, or new footprints nest inside an existing one.

## 2026-11-23 — symbol unit prefix must match entry name

KiCad rejects `Invalid symbol unit name prefix` when a lib_symbols entry is renamed (or `extends` is flattened) but nested units still use the old name (`AP63200WU_0_1` under `AP63205WU`). Rename every `Old_U_S` unit to `New_U_S` in `extract_symbol` / `rename_symbol_tree`. Without that, the schematic fails to load and Update PCB / ratsnest never run.

## 2026-11-23 — schematic pin labels use sheet Y-flip

On a KiCad sheet, symbol instance pin tips are at `(ix + lx, iy − ly)` for library pin local `(lx, ly)`. Labels at `iy + ly` sit on the wrong pin (U4 GND/SW/FB swap). Always place pin labels through `pin_xy` / `label_pin`. Power-symbol and `PWR_FLAG` pins sit at the instance origin — do not offset them. Do not put `PWR_FLAG` on a net that already has a regulator Power-output pin.

## 2026-11-29 — schematic labels outboard; hide IC pin names

**Trigger:** Global labels or pin names sit inside symbol outlines (left-side connector labels at angle 0; vertical passives at 90/270 toward the body; IC pin names filling the box).
**Action:** Point each `global_label` angle so text extends opposite the pin bodyward direction (left pins → 180, right → 0, top → 270, bottom → 90). Use `(justify right)` for 180/270 and `(justify left)` for 0/90 — angle alone does not flip text. Hide `(pin_names … hide yes)` on multi-pin ICs and passives that show names inside the body; keep pin numbers. For crowded R/C nets, stub a short wire outboard and place the label at the stub end.

## 2026-11-23 — mounting holes are M1–M4; jumpers on sch

Corner screw holes use refs **M1–M4** (not H1–H4). `JP_V+`, `JP_VM1`, and `JP_VM2` belong on the schematic with the nets in `docs/NETLIST.md`, not PCB-only.
## 2026-11-23 — KiCad refs must end in a digit

Update PCB / annotation rejects refs whose last character is not a digit (`J_USB`, `JP_V+`, `C40B`). Always use a trailing number (`J_USB1`, `JP_V+1`, `C402`). Power refs starting with `#` are exempt.

## 2026-11-23 — every footprint pad needs a symbol pin

Update PCB warns `No net found for component X pad Y (no pin Y in symbol)` when the footprint has pads the symbol omits (`SH`, USB mirrored A/B, `MP`). Match pad names 1:1 (GCT → `USB_C_GCT_16P`; JST/barrel → `*_MountingPin` with `MP`→GND). Stack same-net pins on one tip; NC unused SBU.

## 2026-11-24 — status LED refs are PWR1/CHG1/USR1

Do not use bare `PWR`/`CHG`/`USR` as references — KiCad annotation requires a trailing digit. Status LEDs are `PWR1`, `CHG1`, `USR1` (values may still read PWR/CHG/USR).

## 2026-11-24 — PCB version owner is title_block + silk

Board rev lives in `hardware/adeptbt.kicad_pcb` title_block `(rev …)` and silkscreen `rev x.y` (from **3.9**: **B.SilkS**, mirrored, with `AdeptBT`). Keep both in sync and only increment z on later ships. Do not reset to an older 2.x series. JLCPCB does not charge extra for bottom silk vs top — include `.GBO` in the Gerber ZIP.

## 2026-11-25 — KiCad save can wipe agent .pro edits

Closing pcbnew/eeschema with an older in-memory project overwrites `adeptbt.kicad_pro` and can drop net classes (e.g. Analog). Edit `.kicad_pro` only while the project is closed, or reload from disk before save. After agent netclass edits: reopen project and confirm Board Setup → Net Classes before saving anything.

## 2026-11-24 — Freerouting leftovers: no invented crossings

For Freerouting leftovers on this density, re-export DSN and run Freerouting again. Do not A*/bridge open pairs through existing copper — that creates shorts. Safe cleanup: widen to ≥0.2 mm, shrink `ant_keepout` south of U1 pads, set `GND_F` pad connection FULL, refill. Leave pour islands if bridging crosses +5V.

## 2026-11-24 — ant_keepout must ban copperpour

`ant_keepout` with `copperpour allowed` still fills GND on F/In1/In2/B under the U1 tip. Set `copperpour not_allowed` (and refill). Keepout box stays south of the south pad row (~y≥50).

## 2026-11-24 — Freerouting leaves zero GND vias

Freerouting with `ignore_net_classes=GND` routes signals on In1/In2 and adds **no** GND stitch vias. After SES import, place clearance-checked through vias on GND (and in-island vias for orphan F.Cu pours at C41/C2/USB). Blind F-only bridges often short; through vias must clear foreign copper on all four layers.

## 2026-11-26 — Freerouting ignore GND needs a clean DSN class name

`ignore_net_classes=GND` matches the **DSN class token**, not the net name. KiCad often exports `Signal,GND` / `PowerMotor,Signal`. Ignoring `GND` alone does nothing — Freerouting then draws long GND runs (J_STEP1-6 → caps). Own netclass + pattern in `.kicad_pro`, then rewrite dual names to the primary (`Signal,GND`→`GND`, `PowerMotor,Signal`→`PowerMotor`) before Freeroute. `neck_width_um` (was 200) necks PowerMotor off 0.8 mm.

## 2026-11-26 — Freerouting -de/-do is batch; GUI vanishes

Passing both `-de` and `-do` enables batch autorouter (`autorouter.enabled` implicit). With a short `dialog_confirmation_timeout`, the clearance-warning dialog auto-dismisses and the window closes before you can watch. To watch: open with `-de` only (`tools/freeroute_gui.sh`), start autoroute in the UI, save `.ses`, then `tools/import_freeroute_ses.sh`.

## 2026-11-24 — check_silk edge refs and Y-down rotate

`EDGE_BODY_OUTLINE` entries are stems (`J_DC`); match with digit-stripped refs (`J_DC1`). KiCad board_xy is Y-down: `fx+lx*c+ly*s`, `fy-lx*s+ly*c`. Ignore `B.SilkS` `gr_text` in front silk×solid checks.

## 2026-11-24 — JLCPCB CPL is not KiCad pos CSV

JLCPCB rejects KiCad `Ref,PosX,PosY,Rot,Side`. Rename to `Designator,Mid X,Mid Y,Layer,Rotation` with `Top`/`Bottom`. Keep KiCad’s PosX/PosY (including negative Y) when Gerbers use the same origin. Owner: `docs/JLCPCB_CPL.csv`.

## 2026-11-24 — JLCPCB BOM designators must match CPL exactly

Do not use ranges (`R2-R6`, `M1-M4`) in the assembly BOM. Use comma lists (`R2,R3,R4,R5,R6`). Every BOM designator must appear in the CPL (and vice versa for SMT). Omit mounting holes from the assembly BOM.

## 2026-11-24 — JLCPCB auto-match can pick the wrong package or part

Do not trust Comment/value keyword matches. Reject 01005 for 0402 footprints, THT resistors for 1206 sense, and isolators for headers named DIGITAL. Lock LCSC in `JLCPCB_ASSEMBLY_BOM.csv` before re-upload.

## 2026-11-25 — Do not blind-widen Freerouted tracks

On this density, raising coil/VM track width in place (0.25→1.0 mm) creates hundreds of clearance/shorts. Change the netclass, rip the affected nets, and Freeroute again.

## 2026-11-25 — DC-005C: jack OD ≠ mate plug

HRO DC-005C datasheet **ø6.4** is the jack barrel OD. The **mate plug is 5.5 mm** (2.0 mm tip). Do not call C84007 a 6.4 mm plug. LCSC “Outside Contact Diameter 6.4 mm” is the jack, not the wall-wart.

## 2026-11-25 — Barrel “does not fit as-is” means pins

C84007 / C55072354 vs board `PJ-063AH` is a **hole pattern** mismatch (tip/sleeve/MP layout), not that the body fails the board envelope. Body size is similar; pads are not drop-in.

## 2026-11-25 — Q_PMOS / Q_NPN pin lib offsets must match the library

For Q_PMOS (G=pin1, S=pin2, D=pin3), the KiCad library offsets are G=(-5.08,0), S=(2.54,-5.08), D=(2.54,5.08). Swapping S and D swaps VIN/VIN_F on Q1. Always verify lib offsets from the `lib_symbols` block in the schematic snapshot — do not guess from the schematic symbol orientation. When a wire crosses a pin that falls between its endpoints, KiCad connects that pin to the wire net; route around or use labels.

## 2026-11-26 — GND via: small outside, large under body, QFN EP array

`gnd_pad_vias.py` walks every SMD GND pad. Skip PTH. `QFN_EP_THERMAL` (U2/U3/U5): thermal via array in EP + F.Cu ties from package GND pins → EP (100% horizontal and/or vertical only — no diagonals); no per-pin vias. Other EPs: skip. ≤2 SMD pads: via outside. Larger: toward origin. `VIA_DIR_EXCEPT` = TE screws only. Repeatable: wipe → this script → Freeroute.

## 2026-11-26 — gnd_pad_vias wipe must re-exec

After mass `Remove()` of tracks/zones, same-process `LoadBoard` returns a dead SWIG object (`FindNet` missing). Wipe, save, then place vias in a child process — do not reload in the wipe process.

## 2026-11-26 — Do not overwrite user footprint placement

When the user has already placed parts (or asks to start from their placement), restore from their board/snapshot and only wipe copper / vias / Freeroute. Do not invent new coordinates for U2/satellites. Sync `route_tmc_local` PLACE to the board after their moves — never the other way around for an active layout pass.

## 2026-11-26 — Vias path “end of script” includes DSN export

When the user asks to run wipe/`gnd_pad_vias` to the end of the script (and stop before autoroute), also export Specctra DSN to `hardware/exports/adeptbt_after_gnd_vias.dsn` and normalize netclass names (incl. dedicated `GND`). Do not launch Freerouting unless they ask.

## 2026-11-27 — gnd_pad_vias must clear foreign pads

Scripted GND vias/dogbones must pass copper clearance (≥0.2 mm + slack) and hole clearance vs non-GND pads/NPTH. Try longer/perpendicular offsets; skip the pad if none fit (`skip_clearance`). Refresh without `--wipe` by stripping locked GND copper then re-exec (SWIG). Hand coil tracks stay.

## 2026-11-27 — Always run DRC after gnd_pad_vias

After every `gnd_pad_vias` run (wipe or refresh), run `kicad-cli pcb drc` and report shorting/clearance (and any RSB/RSA neighborhood hits) before claiming done. Do not skip DRC.

## 2026-11-27 — No via on SMD pad edge (gnd_pad_vias)

Scripted dogbone vias must clear the source SMD pad outline (copper + drill + margin). Same-net overlap passes DRC but is via-in-pad / solder-wick risk. EP thermal vias stay inside the EP on purpose.

## 2026-11-27 — Edge.Cuts must stay locked with parts (sheet origin in board_geom)

Outline size is **85.6×53.98**. Sheet placement on landscape A4 is owned by `tools/board_geom.py` (`BOARD_OX`/`BOARD_OY`). Never translate Edge.Cuts alone — move parts+copper+outline together. After wipe/restore/SES, compare Edge.Cuts bbox to `BOARD_OX/OY + W/H`. Keep the Edge.Cuts rectangle **locked**.

## 2026-11-28 — “Center the board” means PCB on A4, not schematic

User “move board to center of schematic” with an A4 pcbnew screenshot = translate the PCB on the A4 page. Do not shift `adeptbt.kicad_sch`.

## 2026-11-28 — TMC VREF divider/trimpot before route (not after)

TMC2209 current needs a real VREF (divider from `5VOUT`, or a trimpot) even when UART sets `IRUN`. A lone R to GND leaves VREF≈0. **Catch this in schematic review before Freeroute / dense hand route** — adding `RVRF1/2` after the TMC neighborhood is filled is far harder. Prefer: `5VOUT`→16.5k→`VREF`→1k→GND (~0.29 V → ~2.0 A FS @ 0.10 Ω) + UART for 1–1.5 A typical; or leave courtyard for a pot if field trim is required. Size the fixed divider for the **max** current you may need — you cannot raise current above VREF full-scale without changing parts.

## 2026-11-28 — pour_gnd must not overwrite named nets; stitch must clear signals

`assign_gnd_pads` must never `SetNet(GND)` on a pad that already has a non-GND name (C10/C11/C20/C21 pin2 are CPI/VM). Skip stitch vias that fail 0.2 mm clearance to non-GND copper. `ant_keepout`: fab y≥50.5 and x≤20.5 (clears J_SWD); ban copper pour only (allow existing tracks).

## 2026-11-27 — Connector PTH GND still needs stitch vias

`gnd_pad_vias` must not skip PTH on `J_USB1` / `J_DC1` / `J_BAT1` / `J_PWR1`. Place a locked stitch via board-inward of each PTH GND (east for left-edge jacks) with dogbone; keep `primary_only` so perp fallback cannot land outboard.

## 2026-11-27 — Signal Freeroute: strip FR power after SES

`ignore_net_classes` still let Freerouting write Power*/coil copper into the SES (dual-class tokens + Default class on load). Full SES import can replace hand power. Import onto a pre-FR snap, delete unlocked PowerHV/LV/Motor/GND copper whose geometry is not on the snap, keep Signal/Analog; widen thin FR tracks to 0.25 mm (tighten locally if clearance fails).

## 2026-11-28 — gnd_pad_vias pad size must be board-XY

`GetSize()` is pad-local. For via clearance / exit distance use board-axis extents (swap on 90°/−90°). Unrotated size on a −90° electrolytic places the via on the pad. Do not move parts to clear a via-in-pad mistake.

## 2026-11-28 — KiCad refdes: no letter after the number

**Trigger:** Update PCB / netlist says the schematic is not fully annotated, but no `?` refs exist.
**Action:** Do not use a trailing letter after the digit (e.g. `RVRF1A`). KiCad treats that as a unit suffix and fails annotation. Use `RVRF1`/`RVRF2` or put letters before the number (`RVRFA1`). Never put `+` in a refdes either (`JP_V+1` is fragile).

## 2026-11-28 — pour stitch vias must hole-check existing GND vias

**Trigger:** After `pour_gnd`, DRC reports `hole_to_hole` with actual 0.0 mm between two GND vias.
**Action:** `stitch_blocked` must reject candidates within drill radii + 0.25 mm of *any* existing via, including same-net GND. Skipping all GND copper lets stitch points land on prior stitches.

## 2026-11-28 — ant_keepout: ZoneFills API; ban GND pour only

**Trigger:** Antenna keepout still filled with GND after `pour_gnd`; file showed `copperpour allowed`.
**Action:** KiCad 10 uses `SetDoNotAllowZoneFills` (not `SetDoNotAllowCopperPour`). Ban zone fills only — STACKUP is **no GND** in the keepout, not a total copper ban. Do not ban tracks/vias or you break nRESET/D1 and invent shorts when rerouting.

## 2026-11-28 — U1 Raytac is not omit / hand-fit

**Trigger:** Shortfall on `C5118826` suggests customer-supplied omit.
**Action:** Do not omit U1 from PCBA. User cannot place the module. Keep it on the assembly BOM; wait Parts Manager / stock.

## 2026-11-28 — THT screw swap: restore pre-pour; do not refill

**Trigger:** SMD→THT screw swap on a poured board creates zone clearance hits; temptation to refill/patch pours.
**Action:** Restore the pre-pour board, swap footprints (keep pad nets), leave pours empty until the user reviews nets. Do not call zone fill to “fix” the new holes.

## 2026-11-28 — Loose shunts need unique BOM designators

**Trigger:** JLCPCB “Repeated designator” on `JP_V+1` / `JP_VM*` when the shunt accessory line reuses header refs.
**Action:** Give loose parts their own refs (`SHUNT1`–`SHUNT3`). Never put board header designators on an accessory BOM line.

## 2026-11-28 — CPL Mid X/Y must match Gerber origin

**Trigger:** JLCPCB “component may be offset” / auto-align after a board-local CPL (`px−BOARD_OX`, `py−BOARD_OY`) while Gerbers were plotted from the sheet origin (Edge.Cuts at X105.7,Y−78).
**Action:** One frame only — KiCad sheet = Gerbers = CPL (`Mid X=X`, `Mid Y=−Y`). Never subtract `BOARD_OX`/`BOARD_OY`. JLCPCB conversion is columns + pad-center Mid + `jlcpcb_cpl_corrections.csv` via `tools/gen_jlcpcb_cpl.py`.

## 2026-11-28 — JLCPCB BOM/CPL filenames carry the same rev as the Gerber ZIP

**Trigger:** Shipping or uploading PCBA files where `adeptbt-NNN-JLCPCB.zip` could be paired with an older unversioned BOM/CPL.
**Action:** Copy BOM/CPL to `adeptbt-NNN-JLCPCB_ASSEMBLY_BOM.csv` and `adeptbt-NNN-JLCPCB_CPL.csv` (and `adeptbt-NNN-BOM.zip`) with the same `NNN` as the Gerber ZIP. Keep unversioned `docs/JLCPCB_*.csv` as the working owners.

## 2026-11-28 — JLCPCB CPL needs package rotation + pad-center Mid

**Trigger:** JLCPCB placement preview shows connectors/electrolytics (or other packages) rotated or shifted off pads after a raw KiCad pos export.
**Action:** Generate CPL with `tools/gen_jlcpcb_cpl.py`: Mid X/Y = soldered-pad bbox center in Gerber coordinates; add offsets from `docs/jlcpcb_cpl_corrections.csv` (JLCKicadTools DB + per-ref connector fixes). Re-check the online 3D preview before order.

## 2026-11-28 — JLCPCB CPL: footprint origin; preview-proven rotations only

**Trigger:** After pad-bbox Mid and JLCKicadTools blanket rotations, headers floated off holes and SOT/QFN/TSOT (U4, Q*, U2/U3) sat beside their pads.
**Action:** Mid X/Y = KiCad footprint origin in the sheet/Gerber frame. Put only preview-confirmed rules in `jlcpcb_cpl_corrections.csv`. Do not paste the matthewlai DB wholesale. Missing 3D for Extended parts (L1, U1, some R) is a library preview gap if the designator is still in BOM+CPL.

## 2026-11-28 — SOT-23 JLC correction is +180 (not −90); Mid stays footprint origin

**Trigger:** 3.85 preview: headers and U4/U5/U6/Q* pin1 wrong after stripping rotation DB; earlier −90 SOT + pad-center also failed.
**Action:** Keep footprint-origin Mid. Use kibot angles: SOT-23/TSOT-23/SOT-223 **+180**, QFN **+270**, PinHeader_1x **+90**. Do not use matthewlai’s SOT-23 −90 for this board.

## 2026-11-28 — Lock LCSC by verifying resistance (not MPN guess)

**Trigger:** BOM locked `C23226` as 16.5 kΩ / `0603WAF1652T5E`; JLCPCB matched `C23226` = **66.5 Ω** / `0603WAF665JT5E`.
**Action:** Before locking an LCSC code, open the JLCPCB/LCSC part page and confirm the value field. Correct 16.5 kΩ Uni-Royal is **C22812**. Never trust a C-code that disagrees with the MPN on that page.

## 2026-11-28 — JLCPCB BOM: one designator-prefix family per row

**Trigger:** JLCPCB “multiple types of parts, but one type has been matched” on a row that mixes prefixes (`R2…` with `RVREF*`, `J_PWR` with `J_STEP`, `RSA*` with `RSB*`).
**Action:** Split into separate BOM rows that share the same LCSC. Same part is fine; mixed prefixes are not.

## 2026-11-28 — CPL corrections are preview-driven per package

**Trigger:** Same QFN regex fixed U5 but broke U2/U3; TSOT +180 broke U4 while SOT-23 +180 fixed Q*; CP_Elec/JST/PinHeader +90 signs were wrong.
**Action:** Keep only rules confirmed in JLCPCB 3D. Split QFN-20 vs QFN-28. Prefer reference overrides when one LCSC family disagrees. Diode bar/− on cathode matching silk is OK; LED + on KiCad K needs +180.

## 2026-11-29 — BOM Footprint column must equal JLCPCB Package

**Trigger:** C3020560 matched but stayed unchecked; stock was fine (~3k).
**Action:** Put JLCPCB **Package** (e.g. `SMD`) in the BOM Footprint column, not the KiCad footprint name. Put the exact **MFR.Part #** in Comment (no brand prefix). Package/model mismatches force a yellow confirm and leave the row unchecked.

## 2026-11-29 — PinHeader CPL Mid needs pad-column center

**Trigger:** JLCPCB preview showed all 1×N headers shifted up; KiCad origin is pin 1.
**Action:** In `jlcpcb_cpl_corrections.csv`, keep PinHeader rotation and set Offset Y = (n−1)×1.27 mm (half the pin span) so Mid is the pad column center. One rule per `PinHeader_1x0N`. TSOT-23 / U4: −90 (90° CW), not +180.

## 2026-11-29 — BOM Value must match JLC model for auto-check

**Trigger:** C3020560 still unchecked after Footprint=`SMD` and Comment=`USB4105-GF-A`; Value was still `USB-C`.
**Action:** Set Comment, Value, and MPN to the exact JLCPCB MFR.Part #. Footprint column = JLCPCB Package (`SMD` / `Plugin`), not the KiCad name.

## 2026-11-29 — BOM Footprint = EasyEDA package title; Mid = EasyEDA origin

**Trigger:** C3020560 stayed unchecked with Footprint=`SMD`; J_USB Mid at SMD pad row was too inboard; J_DC pad-bbox Mid still off.
**Action:** Put the EasyEDA `packageDetail.title` in the BOM Footprint column (`TYPE-C-SMD_SBC-160S1A-20-S412`, `DC-IN-TH_DC-005C-20A`). Set CPL Mid to the EasyEDA footprint origin mapped onto the KiCad pads (not KiCad origin and not pad-bbox center). Fetch via `https://easyeda.com/api/products/{LCSC}/components`.

## 2026-11-29 — LED-RD CPL correction is 0; check all three LEDs together

**Trigger:** USR1 looked wrong after LED +180; PWR1/CHG1/USR1 share one footprint rule.
**Action:** EasyEDA `LED-SMD_L1.6-W0.8-R-RD` → LED−RD correction **0** (not +180). Change the shared `^LED_0603` rule only; verify cathode marks on PWR1, CHG1, and USR1 in the same preview. BOM Comment/Value/MPN=`KT-0603R`, Footprint=EasyEDA LED title. Split LED rows stay (different prefixes); same LCSC on multiple rows may still need a manual tick.

## 2026-11-29 — PCB rev bump always rebuilds JLCPCB files

**Trigger:** Numeric PCB rev (`x.y.z`) changes for a shippable board edit.
**Action:** In the same change, regenerate Gerbers, CPL (`tools/gen_jlcpcb_cpl.py`), versioned BOM/CPL copies, and `adeptbt-NNN-JLCPCB.zip` / `adeptbt-NNN-BOM.zip` with matching digits. Update `board.md` package path to that ZIP. Do not leave the table on an older package. The user marks **SHIP** next to the rev that was actually ordered.

## 2026-11-29 — KiCad gr_text: do not close the string with `")`

**Trigger:** Editing back silk `gr_text` rev string breaks `kicad-cli` / LoadBoard (`Expecting '('`).
**Action:** Keep the form `(gr_text "…text…"\n\t\t(at …)` — the `"` closes the string; the next child is `(at`. Never write `(gr_text "…")` on one line.

## 2026-11-29 — Front silk A/x.y.z is part of the version owner

**Trigger:** PCB numeric rev bumps (title_block / back silk).
**Action:** Also update front lower-right `A/x.y.z` (`F.SilkS` gr_text) to the same digits. Keep title_block, back `AdeptBT A rev x.y.z`, and front `A/x.y.z` in lockstep.

## 2026-11-29 — South-edge silk: shorten SWD; hide crowded DG refs

**Trigger:** Four 1×2 J_DG headers crowd the south edge next to J_SWD.
**Action:** Prefer short pin silk (`DIO`/`CLK` not `SWDIO`/`SWCLK`). Hide `J_DG2`–`J_DG4` reference silk if needed; keep `J_DG1` (or one visible ref) so the bank is identifiable. Do not invent long labels in that strip.

## 2026-11-29 — A-dio header rearrange: PCB owns components

**Trigger:** User is placing/ripping connectors in pcbnew and says they are not working the schematic.
**Action:** Treat `adeptbt.kicad_pcb` as the component source of truth. Sync or delete schematic symbols to match the PCB; do not ask the user to edit the sch for refdes/footprint adds or removes during that pass.

## 2026-11-29 — AdeptBT packages are lettered A / A1 (never B for A1)

**Trigger:** Package files named `adeptbt-NNN-…` with no board letter, or calling the A-dio line **B**.
**Action:** Historical A packages live under `hardware/gerbers/A/` and `docs/A/` as `adeptbt-a-<NNN>-…`. Active A1 packages under `…/A1/` as `adeptbt-a1-<NNN>-…`. A1 PCB revs continue after A’s 3.96 (3.97…). Silk is `AdeptBT A1.<NNN>`. Do not use letter **B** for AdeptBT until that future board is started.

## 2026-12-20 — Pre-pour snapshot must stay unfilled

**Trigger:** `hardware/snapshots/pre-pour-A1-397.kicad_pcb` was byte-identical to the poured A1.398 board, so a restore from that name would keep GND fill.
**Action:** After pour, keep the pre-pour snapshot as the unfilled board (`filled_polygon` 0). Never copy the poured `.kicad_pcb` onto a `pre-pour-*` name. Confirm fill count before calling a file pre-pour.

## 2026-12-20 — pour_gnd: add replacement zones before BOARD.Remove

**Trigger:** `tools/pour_gnd.py` failed on KiCad 10.0.8 with `ZONE.Outline()` returning an unwrapped SWIG pointer after `clear_gnd_zones` removed the last zone.
**Action:** Create the new GND zones and `ant_keepout` first, then `Remove` the old ones. Save and reload before `ZONE_FILLER`. Do not call `Outline()` / `GetLayerSet()` after the board has zero zones.

