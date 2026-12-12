# Sourcing revision validation

| Check | Baseline | Updated |
|---|---:|---:|
| Native KiCad version | 9.0.8 | 9.0.8 |
| ERC findings | 0 | 0 |
| DRC errors | 3 | 3 |
| DRC warnings | 0 | 0 |
| Unconnected pads | 0 | 0 |
| Schematic parity findings | 0 | 0 |
| Plated drill hits | 614 | 614 |
| Unplated drill hits | 0 | 0 |
| J4 and U7 pin or center changes | 0 | 0 |
| DNP population changes | 0 | 0 |

## Changes and blockers

C10/C16 and C23/C24 have Samsung sourcing fields, with unchanged land geometry and electrical values. F1/F2 now carry Littelfuse candidates and retain their DNP flags. F2 alone has a new manufacturer-specific footprint and nominal STEP model, plus a 0.085 mm leftward adjustment and eight local bottom-side track edits. J4 and U7 stay on their original SMT footprints. Q11/Q13 retain the exact design. The populated equipment mounting heights, all holes and the six-layer stackup are unchanged.

J4 posts and U7 plated hole proposals conflicted with existing objects. J4 and U7 trial reports are in connector_trials. R25 and R27 retain their existing values pending rail qualification and exact sourcing. F1 needs a final land, solder and fault coordination review. The PCB remains on engineering hold and the three baseline mechanical courtyard errors remain.

The BOM audit compiled the 83 incoming lines into 66 quote lines, 985 nominal pieces plus a separate 565-crimp quote. The partial public-catalog estimate is USD 431.84 for 61 available LCSC lines after rounding minimums and multiples. No shipping, taxes, blanks, stencils, evaluation samples or supplier-only quote lines are included.

- [Baseline DRC](baseline/drc.txt) and [ERC](baseline/erc.txt)
- [Final DRC](final/drc.txt) and [ERC](final/erc.txt)
- [Local geometry delta](final/layout_comparison.txt), [all socket pins](final/socket_pin_comparison.csv) and [nominal F2 STEP check](final/f2_model_clearance.csv)
- [Electrical choices](../../../docs/hardware/component_substitutions.md), [vendor evidence](../../../docs/hardware/component_sourcing.md) and [socket assessment](../../../docs/hardware/connector_compatibility.md)
