# Historical LCSC sourcing review for R66

> See the [R67 repair record](../engineering/repair-r67/README.md) for the current population.

This revision supersedes the earlier sourcing recommendations. It changes the actual KiCad schematic and board component properties for 14 references, not only the purchasing list. All changed components retain their original DNP flags and footprints. LCSC is the sole requested procurement channel; no alternative distributor is authorized.

## Active design changes (still DNP)

| References | Selected MPN | LCSC | Quantity for five | Evidence |
|---|---|---|---:|---|
| C7–C9, C13–C15, C18, C19, C21, C22 | GRM32ER71A476ME15K | [C3909083](https://www.lcsc.com/product-detail/C3909083.html) | 50 | Cached listing: 967; 47 µF, 10 V, X7R, 1210, ±20% |
| R25 | RC0603FR-071M33L, 1.33 MΩ ±1% | [C482628](https://www.lcsc.com/product-detail/C482628.html) | 5 | Imported 2026-12-12 snapshot: 3,700 |
| R26 | RT0603BRD07200KL, 200 kΩ ±0.1% | [C728585](https://www.lcsc.com/product-detail/C728585.html) | 5 | Cached listing: 183,120 |
| R27 | RC0603FR-071M13L, 1.13 MΩ ±1% | [C482614](https://www.lcsc.com/product-detail/C482614.html) | 5 | Imported 2026-12-12 snapshot: 2,700 |
| R28 | RT0603BRD07210KL, 210 kΩ ±0.1% | [C861223](https://www.lcsc.com/product-detail/C861223.html) | 5 | Cached LCSC C2137861 alternative table: 1,980; pack multiple estimated from displayed minimum of 20 |

The capacitor substitution preserves nominal ratings and case size. Check the exact component height and effective capacitance versus DC bias, temperature, aging and tolerance. No physical qualification is claimed.

## Feedback-divider screen

TI TPSM828303 recommends 200–600 kΩ for the low-side resistor; see https://www.ti.com/lit/ds/symlink/tpsm828303.pdf . The revised low-side values therefore remain at 200 kΩ and 210 kΩ rather than using a lower-resistance divider. Static bounds use 495–510 mV FB reference, ±70 nA FB leakage, independent ±1% high-side and ±0.1% low-side tolerances. The extra temperature screen assumes high-side ±100 ppm/K and low-side ±25 ppm/K, independent worst-case, with a 100 K departure from nominal. Formula: Vout = Vfb(1+Rhigh/Rlow) ± Ifb × Rhigh.

| Rail | Original nominal | Revised nominal | Static screen at nominal resistor temperature | Additional ±100 K resistor TCR screen |
|---|---:|---:|---:|---:|
| V_LTE | 3.800 V | 3.825 V | 3.658–4.033 V | 3.619–4.077 V |
| V_RADAR | 3.300 V | 3.190 V | 3.051–3.364 V | 3.019–3.400 V |

The lower radar nominal provides margin against the XM125 recommended 3.45 V maximum (recommended minimum 2.97 V), but the supply also feeds other loads. Verify every load's acceptable voltage range, actual module supply interface, converter behavior, ripple, transients, startup, power sequencing, voltage drop and temperature on hardware. The static screen is not a guarantee of safe operation. Do not populate or energize the DNP circuits until qualified.

## Remaining LCSC-only blockers

* U7: 10 Samtec SSW-113-22-G-S-VS SMT strips. No verified exact LCSC SKU or available mechanically qualified drop-in replacement. Request an exact-MPN special quotation from LCSC only. The alternative SSM-113-S-SV-P-TR (C6235042) has a different land pattern and height and was listed out of stock. Do not mount FH-00780 (C2685211) on this layout: the archived native trial yielded 167 shorts and 10 opens. Hanxia 8+5 SMT strips have overlapping end housings at nominal pitch and different lands; not adopted. Further footprint/routing revision requires native KiCad and manufacturer dimensional drawings. No speculative rerouting is included here.
* U19–U22: 20 Panasonic AQY221R2VY (C2936861). The supplied snapshot reports zero; an older cached LCSC product-image listing reported 674. These are conflicting, not a current stock confirmation. AQY221R2VW (C2152166) is the same family with alternative reel orientation but has no confirmed stock. Request exact part or reel variant through LCSC; do not reduce the 40 V load rating or alter protection circuitry merely for availability.
* J4: existing SSW-120-22-G-D-VS (C5761919) snapshot 6, required 5; no spare margin beyond one. Keep original. FH-00148 footprint trial failed; not adopted.
* Q11/Q13: retained exact C42231658, supplied snapshot 10, requirement 10; no stock margin. Reconfirm before buying.

The retained R66 purchasing CSV contains **64 lines and 975 pieces** for five boards, including four housing rows. It omits the U7 socket pair and the 565 optional crimp contacts. The earlier totals and cached prices cannot be used for purchasing. The [R67 inspection BOM](../engineering/repair-r67/inspection-bom.csv) and [separate sourcing holds](../engineering/repair-r67/loose-and-blocked.csv) supersede that list for engineering review. Reconfirm exact MPNs and stock through LCSC before any approved order.

## Validation and release limitations

Static source comparison against the supplied archive confirms all PCB non-property content and all changed symbol non-property content are identical. Pad numbers, locations, nets, traces, vias, zones, board outline, drills, mounting, 3D geometry and DNP flags were not changed. The previous native KiCad reports are historical, not validation of this revision. A subsequent native KiCad 9.0.8 run found zero ERC findings, unconnected pads, schematic parity issues, or DRC warnings. The three prior courtyard errors and the F1 land-pattern hold remain. Existing fabrication and stencil geometry is retained byte-for-byte; the RFQ package updates the BOM and placement value text, not native Gerber generation. Prior RFQ packages under manufacturing/rfq are historical. The 140 A propulsion design remains unqualified. RFQ/DFM only; not a manufacturing or powered-test release.
