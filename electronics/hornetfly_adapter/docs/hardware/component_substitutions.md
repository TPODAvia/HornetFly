> **LCSC-only follow-up:** [Current revision and unresolved blockers](lcsc_only_review.md). Earlier sourcing figures, retained resistor values and native validation below describe the preceding revision; they are historical where superseded. No non-LCSC procurement is authorized. Fresh native KiCad validation is pending.

# Component substitutions

## Capacitors

C10/C16 replace the earlier Murata purchasing candidate GRM1885C1H220JA01D with Samsung CL10C220JB8NNNC at 22 pF, C0G, 50 V, ±5%. The [Samsung drawing](https://static6.arrow.com/aropdfconversion/319a74f40bb0176ae5dcb3229bc5244299f7fbd2/specsheetcl10c220jb8nnn20250614.pdf) gives a standard 1.6 × 0.8 mm body and compatible end terminals for the existing 0603 layout. These are BEC and servo feedback feed-forward capacitors. Placement, pad geometry and DNP status are preserved. The converter loop remains a hardware qualification item.

C23/C24 replace GRM188R71A105KA61D with Samsung CL10B105KP8NNNC at 1 µF, X7R, 10 V, ±10%. [Samsung’s characteristic data](https://product.samsungsem.com/mlcc/CL10B105KP8NNN.do) gives typical capacitance changes of −16.45% at 5 V and −8.06% at 3.3 V. That is approximately 0.835 µF at C23 on BEC_5V and 0.919 µF at C24 on OP_3V3 at 25 °C before tolerance, temperature, aging and measurement variation. The parts match the existing 0603 lands. Check load switch turn-on droop and effective minimum capacitance on hardware. DNP is preserved.

## Feedback dividers (historical comparison, superseded by LCSC-only review)

Native U5 and U6 are TPSM828303ARDSR. The board nets verify R25/R26 on V_LTE and R27/R28 on V_RADAR, each with a 200 kΩ low side. The [TI data sheet](https://www.ti.com/lit/ds/symlink/tpsm828303.pdf) specifies 495–505 mV PWM feedback, up to 510 mV in PFM under the stated output-capacitance condition, and up to 70 nA FB leakage. The screening bounds use ±1% resistors, 495–510 mV reference and a conservative ±70 nA contribution multiplied by the high-side resistor. Dynamic effects and sense drop are outside this calculation.

| Rail | Retained nominal | Proposed nominal | Retained static screen | Proposed static screen |
|---|---:|---:|---:|---:|
| V_LTE | 3.800 V | 3.825 V | 3.604–4.037 V | 3.628–4.064 V |
| V_RADAR | 3.300 V | 3.325 V | 3.133–3.503 V | 3.156–3.530 V |

The proposed radar value exceeds the XM125 recommended 3.45 V maximum in this static screen. The retained divider also warrants review before population. V_RADAR feeds XM125 VIN and the optional LiDAR selector as well as U2. The LTE screen uses the [SIMCom 3.4–4.2 V core VBAT range](https://files.waveshare.com/upload/5/52/SIM7600G%28-H%29_SIM7600NA%28-H%29_Hardware_Design_V1.08.pdf#page=24) as context. It still needs module-side voltage measurements during transmission and startup, across R46, the socket, and the harness. R25 and R27 retain their existing values and DNP status. The proposed E96 parts are sample quote lines only. [XM125 operating conditions](https://content.codico.com/fileadmin/media/download/datasheets/superior-sensor-technology/Acconeer_XM125_datasheet.pdf#page=12)

## Fuse candidates

The [Littelfuse 451 series drawing](https://www.littelfuse.com/assetdocs/fuse-451-and-453-datasheet?assetguid=533cd5cc-956c-4243-867f-6ab5a62f6ba1) shows 1.96 × 3.15 mm pads with a 2.95 mm gap. The original patterns use 2.10 × 3.00 mm pads and a 3.40 mm gap. The larger inner gap reduces overlap at the inside of the terminal. The adopted F2 footprint uses the recommended pad size, 4.905 mm center spacing and a nominal STEP envelope. F2 shifted 0.085 mm left. Eight local B.Cu tracks were adjusted across BEC_5V, OP_5V and OP_I2C0_SCL to keep attach and clearance. F1 uses the existing land pattern with a solderability hold. A trial of the recommended pad width at F1 conflicted with the BEC via, polarity trace and protected-supply copper next to H6. The supplier should quote F1 with the as-routed copper while engineering decides the final layout.

Both parts remain DNP. F1 protects only the accessory branch. F2 is in series with the Orange Pi supply. Nominal 6.3 A and 4 A ratings and the published interruption tests are selection inputs. The project still needs measured normal current, startup inrush, temperature derating, time-current coordination, pack fault current and wiring constraints. Preserve the power-stage hold.

## Mechanical and native verification

The updated [seven-group STEP](../../mechanical/assembly/HornetFly_Sourcing_Grouped.step) retains the module, housing and mounting placement. The [F2 solid check](../../validation/current/sourcing/final/f2_model_clearance.csv) found no intersections with nearby component envelopes, the nominal carrier, ducts or module models in the screened area. Actual mating and cable insertion require hardware. [Native layout comparison](../../validation/current/sourcing/final/layout_comparison.txt) shows no changes to pad nets, drills, DNP flags, mounting positions or either inner ground-plane area. The remaining native courtyard markers are the three baseline pairs H6/F1, H6/D7 and H7/U11.
