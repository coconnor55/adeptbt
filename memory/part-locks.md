# Part locks (JLCPCB)

Canonical SKU table: `docs/JLCPCB_BOM.md`. This note is **why**, not a second BOM.

2026-11-22. **JLCPCB-first.** Prefer LCSC parts that PCBA can place.

| Decision | Choice | Why / rejected |
| --- | --- | --- |
| MCU | Raytac MDBT50Q-1MV2 C5118826 | **Must be JLCPCB-placed** — do not omit / do not hand-fit (no rework gear). User ordered ×2 (2026-11-28). No JLC drop-in; keep LCSC / Parts Manager stock for PCBA |
| Drivers | **TMC2209-LA-T C2150710** | Locked 2026-11-28. Same QFN as LA `C465949`; LA shortfalls; LA-T ~23k stock |
| Screws ×3 | **C69810** WJ124-3.81-06P THT | Locked 2026-11-28 on pre-pour PCB **3.80**. Pad centers match old TE SMD; no pour yet. Old TE C3816695 rejected for stock |
| Charger | **MCP73871** C5121473 | Locked. TP4056 is cheaper/Basic but needs extra protect; MCP73871 is Extended with better power-path |
| Buck | AP63205WU-7 C2071056 | Vin to 32 V covers 12–18 V |
| LDO | AMS1117-3.3 C6186 | Basic |
| TVS | **SMBJ24A** | VIN ≤18 V (auto) — not SMBJ18A |
| Barrel | **C84007** HRO DC-005C-20A (3 A, 5.5×2.0 mate) | Locked 2026-11-25. Tip=`VIN_RAW`, sleeve+switch=`GND`. Footprint `BarrelJack_HRO_DC-005C-20A_Horizontal`. **C55072354** 10 A rejected |
| Outs | MMBT2222A C8512 + 1N4148W C81598 | Basic |

2026-11-24. Locked passives/connectors from JLC quote after rejecting bad auto-matches (01005 for C1…, THT for RSA, ADUM for J_DG1). Full table: `docs/JLCPCB_BOM.md`. LEDs provisional **C2286** red.

2026-11-25. Sense locked **0.10 Ω** 1206 **C346768** (CSR1206FKR100, ±1%, 0.5 W). Replaces **C858775** 0.12 Ω. ~1.92 A RMS at VREF=2.5 V; ~0.4 W at 2 A RMS (0.5 W part — usable, not generous; prefer 1 W 1206 when stocked).

2026-11-28. Sense → **C50314668** (LRAN12CJTR100, 0.10 Ω ±5% 1 W 1206, ~4.2k stock). Same footprint/value; looser tol, higher power. Replaces **C346768** (shortfall).

Footprint file `TE_2383945-6_…` is **geometry only** (same 3.81 mm pitch); silkscreen/value is **2383941-6**.

2026-11-25. Male headers locked for JLC wave (Extended, high stock): **C492401** 1×2 (JP_VM×2), **C49257** 1×3 (JP_V+), **C6332198** 1×5 (SWD), **C37208** 1×6 (DG), **C6332200** 1×7 (AN).

2026-11-25. Barrel locked **C84007** (DC-005C-20A). Footprint `AdeptBT:BarrelJack_HRO_DC-005C-20A_Horizontal` on `J_DC1` (PCB **3.62**); tip=`VIN_RAW`, sleeve+switch=`GND`.

2026-11-25. Jumper shunts ×3: BOOMELE capped **C100114**. Only three jumper sites on the board; accessory (not CPL).

2026-11-28. Shunt BOM refs **SHUNT1–3** (not `JP_V+1`/`JP_VM*`) — JLCPCB rejects repeated designators.

2026-11-28. RVRF1/2 **16.5k** Uni-Royal **C22812** (`0603WAF1652T5E`). Never **C23226** (that is 66.5Ω).

2026-11-29. **J_USB1 C3020560** stays a **manual tick** on JLCPCB matching (Assembly Difficulty High). Do not chase BOM Footprint/model strings to force auto-check. Preview placement OK on PCB **3.94**; package now **3.95**.
