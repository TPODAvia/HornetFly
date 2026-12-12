# Routing rule audit and width root causes

The committed project setup, net-class assignments, constraints, severities and custom rules are unchanged from Rev65. The 0.20 mm global width and copper clearance apply alongside the 0.50 mm copper-to-edge, 0.25 mm hole constraints, 0.30 mm drill minimum and 0.10 mm minimum via annular width. Project net classes define routing defaults. The layer-conditional custom rules set enforceable widths for power. Where conditions overlap, later matching specific rules set the effective minimum, such as the 0.40 mm In2.Cu airspeed rule following the 0.25 mm general airspeed rule. No local exception was added. Fine-pitch escape areas still require a land-pattern and fabricator capability review.

L2 remains the common ground reference with its inherited LTE exception. The mechanical chassis zones H1–H7 retain the existing internal escape restrictions. All added In2.Cu segment envelopes were screened against the midpoint planning rectangle. The rectangle remains a planning reservation with existing retained crossings.

## Why the native and source totals differed

KiCad 9.0.8 limits track-width reports to 199 markers. Its engine provides a higher cap for clearance and unconnected-item checks. The track-width provider stops traversing items when the cap is reached, including when `--all-track-errors` is set. The native baseline reports 199 UUIDs and the source scan identifies 221. Every reported UUID, minimum and actual width matched the scan. On an isolated diagnostic copy, removing reported width objects exposed all 22 additional UUIDs using the same KiCad rules. Eleven locked baseline objects also remained visible on the copy. The diagnostic copy was discarded. Rule precedence, aggregation and differing limits do not account for the difference on this board. [KiCad 9.0.8 DRC engine](https://github.com/KiCad/kicad-source-mirror/blob/9.0.8/pcbnew/drc/drc_engine.cpp) · [Track-width provider](https://github.com/KiCad/kicad-source-mirror/blob/9.0.8/pcbnew/drc/drc_test_provider_track_width.cpp) · [KiCad PCB Editor manual](https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html)

## Main root causes

| Region or family | Evidence and remaining decision |
| --- | --- |
| BEC_5V main output and fanout | Rev65 had 128 undersized segments, including 60 on In2.Cu and 57 on F.Cu. A full automatic reconnect joined all terminals mostly at 0.20 mm and lost most existing wide copper. An outer-only 0.75 mm trial left 11 opens. Both were rejected. Retained power branches need coordinated re-layout around the actual converter land pattern and downstream terminals. Verified loads, voltage-drop budget and assembly stackup are needed to rate them. |
| Switched and servo distribution | Distribution routes share crowded fanouts around the midsection and existing inner-layer lanes. A full servo reroute used 0.35 mm internally against the 0.70 mm rule and was rejected. Physical copper already under other same-net copper was cleaned where the geometry and checks supported deletion. |
| LiDAR power | Reconstructed the entire V_LIDAR route at the 0.25 mm minimum. Native checks confirm connectivity and no width errors for the reconstructed net. Current capacity and transient behavior remain qualification requirements. |
| Airspeed and radar supplies | Narrow escapes and nearby sensor/LDO fanout constrain the local reroutes. The outer-only airspeed experiment opened the rail. The internal trial used 0.25 mm against the required 0.40 mm and was rejected. A U2 move cleared its courtyard and created power discontinuities after local rerouting. Retained the original placement. |
| Sensed load-side rails | Full replacement introduced opens. Preserve shunt-series topology and Kelvin geometry. Limited removal of copper fully covered by existing same-net copper preserves the physical tap. |
| FC, gimbal and miscellaneous rails | Local escapes meet fixed connector and edge geometry. Some proposed widening paths increased copper-to-edge errors. The affected UUIDs remain in the final inventory, with required widths retained. |

[Baseline width inventory](baseline/track_widths.csv) · [Additional native baseline markers](baseline/additional_native_width_markers.json) · [Final width inventory](final/track_widths.csv) · [Final groups by layer and rule](final/track_width_groups.csv)
