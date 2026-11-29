# AdeptBT — JLCPCB assembly BOM

Owner for PCBA quotes. Generated from schematic `hardware/adeptbt.kicad_sch` / PCB **3.97** (A1).

**Upload file:** [`JLCPCB_ASSEMBLY_BOM.csv`](JLCPCB_ASSEMBLY_BOM.csv) (working owner)  
**CPL (positions):** [`JLCPCB_CPL.csv`](JLCPCB_CPL.csv) (same as `hardware/exports/adeptbt_cpl.csv`)  
**Versioned upload set (must match Gerber ZIP digits):** `hardware/gerbers/A1/adeptbt-a1-397-JLCPCB.zip` + [`docs/A1/adeptbt-a1-397-JLCPCB_ASSEMBLY_BOM.csv`](A1/adeptbt-a1-397-JLCPCB_ASSEMBLY_BOM.csv) + [`docs/A1/adeptbt-a1-397-JLCPCB_CPL.csv`](A1/adeptbt-a1-397-JLCPCB_CPL.csv) (also in [`docs/A1/adeptbt-a1-397-BOM.zip`](A1/adeptbt-a1-397-BOM.zip)). Board **A** packages live under `hardware/gerbers/A/` / `docs/A/` as `adeptbt-a-<NNN>-…`.

### Coordinate frame (one only)

PCB, Gerbers, and CPL use the **KiCad sheet frame** (plot without drill/place origin): Mid X = X, Mid Y = −Y. `BOARD_OX`/`BOARD_OY` only place the outline on A4 — they are not a fab origin. Do not convert to board-local coordinates.

**JLCPCB conversion** (stable, only these steps): rename columns → KiCad footprint-origin Mid → add preview-proven [`jlcpcb_cpl_corrections.csv`](jlcpcb_cpl_corrections.csv). Regenerate with `tools/gen_jlcpcb_cpl.py`. Do not use pad-bbox center or blanket rotation DBs without a preview check.

### CPL format (JLCPCB)

KiCad’s raw pos CSV (`Ref,PosX,PosY,Rot,Side`) is **rejected**. Use columns:

`Designator,Mid X,Mid Y,Layer,Rotation`

with `Top`/`Bottom`, millimetres (optional `mm` suffix).

Prefer LCSC / JLCPCB assembly. **Verify live stock and LCSC codes before order.** Blank `LCSC Part #` means THT hand-solder or not locked.

## Quote package

1. `hardware/gerbers/A1/adeptbt-a1-397-JLCPCB.zip` (Gerbers + drill + versioned BOM/CPL).
2. If JLCPCB asks for BOM/CPL separately: `docs/A1/adeptbt-a1-397-JLCPCB_ASSEMBLY_BOM.csv` and `docs/A1/adeptbt-a1-397-JLCPCB_CPL.csv` (same `397` as the Gerber ZIP). Do not mix with an older rev or with board **A** `adeptbt-a-396-…` files.
3. Order: **Standard PCBA** + **X-ray** (Raytac + TMC2209 QFN).

## Locked LCSC (do not substitute without a decision)

| Designator | MPN | LCSC | Notes |
|------------|-----|------|-------|
| U1 | MDBT50Q-1MV2 | **C5118826** | Extended; Standard + X-ray; watch shortfall |
| U2, U3 | TMC2209-LA-T | **C2150710** | Extended; X-ray; same QFN as LA C465949 |
| U4 | AP63205WU-7 | **C2071056** | Extended |
| U5 | MCP73871 | **C5121473** | Extended |
| U6 | AMS1117-3.3 | **C6186** | Basic |
| Q1 | AO3407 | **C22751455** | Extended |
| Q2, Q3 | MMBT2222A | **C8512** | Basic |
| D1 | SMBJ24A | **C5178956** | Extended |
| D2, D3 | 1N4148W | **C81598** | Basic |
| L1 | LQH66SN4R7M03L | **C703091** | Extended |
| F1 | SMD1812-200C-30V | **C2760293** | Extended 2 A hold |
| J_USB1 | USB4105-GF-A | **C3020560** | Extended; Footprint=`SMD`; Assembly Difficulty High — may need manual check |
| J_BAT1 | S2B-PH-SM4-TB | **C295747** | Extended; DNP OK wart SKU |
| J_STEP1/2, J_PWR1 | WJ124-3.81-06P | **C69810** | THT 3.81 mm wave; replaces TE C3816695 |
| JP_VM1, JP_VM2 | XFCN PZ254V-11-02P | **C492401** | Extended wave; 1×2 male 2.54 mm |
| JP_V+1 | BOOMELE 2.54-1*3P | **C49257** | Extended wave; 1×3 male |
| J_SWD1 | Hanbo HB-PH3-25415PB2GOP | **C6332198** | Extended wave; 1×5 male |
| J_DG1–4 | XFCN PZ254V-11-02P | **C492401** | Extended wave; four 1×2 Dn+GND (A-dio) — same as JP_VM |
| J_AN1–4 | BOOMELE 2.54-1*3P | **C49257** | Extended wave; four 1×3 AINn+3V3+GND (A-dio) — same as JP_V+ |
| SHUNT1–3 (for JP_V+1 / JP_VM1 / JP_VM2) | BOOMELE 2.54 capped | **C100114** ×3 | Loose 2-pin jumpers; unique BOM refs — do not reuse header designators; not in CPL |
| C1… (100n 0402) | CL05B104KO5NNNC | **C1525** | Basic — not 01005 |
| C2 | CL10A105KB8NNNC | **C15849** | Basic |
| C10, C20 | CL10B223KB8NNNC | **C21122** | Basic |
| C4, C40, C50 | CL21A106KAYNNNE | **C15850** | Basic |
| C12, C22, C60, C61 | CL21A475KAQNNNE | **C1779** | Basic |
| C41, C51, C412 | CL21A226MAQNNNE | **C45783** | Basic |
| C15, C25, C31 | RST100UF25V004 | **C4747964** | Extended SMD elec |
| R2–R6 | 1k 0603 | **C21190** | Basic |
| RCC1/2 | 5.1k 0603 | **C23186** | Basic |
| RPROG1 | 2k 0603 | **C22975** | Basic |
| RVREF1/2 | 1k 0603 | **C21190** | Basic — VREF divider bottom (with RVRF1/2) |
| RVRF1/2 | 16.5k 0603 | **C22812** | Extended Uni-Royal 0603WAF1652T5E — VREF top (~0.29 V → ~2.0 A FS @ 0.10 Ω). **Not C23226** (that is 66.5 Ω) |
| RSA/RSB | LRAN12CJTR100 | **C50314668** | Extended SMD **0.10 Ω** ±5% 1 W — not THT; replaces C346768 (stock) |
| PWR1, CHG1, USR1 | KT-0603R | **C2286** | Basic red; BOM Footprint=`LED-SMD_L1.6-W0.8-R-RD`; CPL LED rot 0 (not +180); split rows by prefix |

## Rejected auto-matches (do not re-accept)

| Designator | Bad match | Why |
|------------|-----------|-----|
| C1… 100n | C161362 (01005) | Footprint is **0402** |
| RSA/RSB | C714389 (THT MOF) | Footprint is **1206 SMD** |
| J_DG1 | C33845697 (ADUM340 isolator) | Part is a **1×06 header**; Comment “DIGITAL” poisoned match |

## THT

| Designator | Part |
|------------|------|
| J_DC1 | **C84007** HRO DC-005C-20A (3 A; 5.5×2.0 mate). BOM Footprint=`DC-IN-TH_DC-005C-20A` (EasyEDA) |
| M1–M4 | M2 holes — mechanical only (omit from assembly BOM) |

Male pin headers are locked above for **wave soldering** with the rest of THT.

## Locked decisions

| Decision | Choice |
|----------|--------|
| Screw current | **C69810** WJ124-3.81-06P THT (was TE 2383941-6) |
| Charger | **MCP73871** (not TP4056) |
| VIN max | **18 V** → **SMBJ24A** |
| DC inlet | **C84007** DC-005C (5.5×2.0 mate, 3 A) on `VIN_RAW` parallel with screw |

## Film-scanner / wall-wart

- 12–18 V → barrel and/or screw → protect → VIN → VM + buck.
- Optional DNP: `J_BAT1`, `U5`, related charger caps for wart-only SKUs.

## Regen

```bash
/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli sch export bom \
  --fields "Reference,Value,Footprint,QUANTITY,DNP" \
  --group-by "Value,Footprint" --exclude-dnp \
  -o hardware/exports/bom_from_sch.csv hardware/adeptbt.kicad_sch
# Then re-run the assembly CSV builder / edit locks in this doc.
```
