# Isolated mounting rings and power routing review

This update supersedes earlier chassis and copper notes. The prior Wide Review project remains separate. No manufacturing or powered release.

The schematic removes the shared chassis bus. H1–H7 retain their individual plated rings and hardware keepouts. Both R77 pads are isolated and its DNP state is unchanged. The PCB removes 15 tracks and one via and extends the mounting hardware track restriction to all nets on In2. Conductive fasteners or a common frame can still connect the exposed rings externally.

## Copper changes

I widened the inner switched output above the blower aperture, increased the inner battery input and midpoint fill and shifted a short OP_3V3 section away from Q11. The source pour was trimmed locally to widen the narrower drain approach. No changes to the switching topology, connector locations or component population.

| Sample of filled copper | Previous mm | Current mm |
|---|---:|---:|
| VBAT_RAW front at X 140 | 2.18 | 2.84 |
| FC_SW_VBAT In2 at X 119 | 4.72 | 10.81 |
| VBAT_RAW In2 at Y 109 | 3.74 | 9.34 |

These are gross sampled polygon spans, including the sum of separate parts of a cut. They do not measure current distribution, the minimum cross-section or thermal performance. The sampled Q11 feed still falls below the 4 mm outer track review value. The design has no 140 A qualification. Gate control, sensing and other supply support connections remain incomplete.

## Native checks

KiCad 9.0.8 after saving, reopening and refilling. ERC and parity returned zero findings. No clearance or short markers. All 25 retained supply and return groups remain connected. The 203 existing opens include 27 held power and gate connections. Six courtyard errors and 58 footprint mismatch warnings remain. All 202 footprints retained their locations, orientations, sides and DNP states.

[Current checks](../../../validation/current/power_rebuild/) and [previous results](../../../validation/current/power_rebuild/before/).
