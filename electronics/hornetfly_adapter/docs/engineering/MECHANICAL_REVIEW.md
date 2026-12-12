# Mounting and footprint review

Scope covers H1–H7, the six courtyard pairs flagged by KiCad, and the shared DBV footprint used by U2 and U12. This is a local review of the midpoint revision.

## Verified changes

- All seven case footprints match the defined positions, Ø3.2 mm plated drills, Ø5 mm isolated copper lands and Ø6 mm hardware reserve on both sides. The board and housing geometry were preserved.
- Shifted D5 from (145.00, 113.00) to (145.00, 112.72) mm and adjusted the local connected track ends. This clears the H6 courtyard on the back of the board. The updated STEP gives 0.524 mm to the hardware reserve and zero positive-volume intersections with the nearby solids checked. D5 remains DNP.
- Corrected the molded body drawing for U2 and U12 on the fabrication layers, including the shared footprint library. The old 3.00 × 3.80 mm rectangle depicted the lead span as part of the body. The new 3.05 × 1.75 mm rectangle uses the maximum molded width and length from TI's DBV0005A drawing, excluding flash per the package notes. The copper, paste, mask and courtyard were preserved. The alternate 0.65 × 1.10 mm lands are 0.05 mm wider than TI's example. [TI TPS7A20 datasheet](https://www.ti.com/lit/ds/symlink/tps7a20.pdf#page=56)

## Remaining clearance findings

The nominal model was intersected with a Ø6 mm vertical cylinder spanning both sides of the PCB. This checks intrusion into the specified hardware reserve and provides no dimensional certification of the purchased fastener. The following values exclude solder fillets, assembly tolerance, tool access and hose installation.

| Remaining pair | Nominal STEP result |
|---|---|
| H6–R56 | 0.280 mm model clearance |
| H6–F1 | 0.081 mm model clearance |
| H6–D7 | 0.200 mm model clearance |
| H6–U2 | 0.379 mm model clearance |
| H7–U11 | 0.0028 mm³ of overlap with the reserved cylinder |

The U11 result uses the local reconstructed STEP. Resolve with the selected screw, washer, tool and connected tubing before fitting U11. The supplier STEP link returned HTTP 403 in this environment. TE confirms the specified sensor is the eight-lead through-hole dual-sideport variant in the family drawing. [TE part and drawings](https://www.te.com/en/product-4525DO-DS5AI001DP.html)

The H6 courtyard conflicts correctly describe tight assembly space even where nominal solids miss the cylinder. Small moves of R56, F1, D7 and U2 were tried. None cleared the corresponding overlaps without introducing other conflicts under the tested copper geometry. F1 and R56 also lack finalized part numbers. Maintain the full mounting reserve and the remaining DRC findings until the assembly and local routing can be qualified.

## Validation

Native KiCad 9.0.8 after refill. Zero open connections, zero shorts, zero ERC findings, zero parity findings, five courtyard errors and 58 footprint mismatch warnings. No check was disabled. The updated export is `Mechanical.step` (historical export). [Native DRC](../../validation/current/mechanical/drc.txt) and [ERC](../../validation/current/mechanical/erc.txt). The project remains on engineering hold.
