# HornetFly battery and protection routing candidate

Based on the Rev66 power-only rebuild. Ordinary signal traces remain deferred. The schematic, board outline, placements, net classes and width rules are unchanged.

This pass retained compliant copper on the protected supply branches. Native opens on the previously held nets decreased from 48 to 41. The original seven gaps on BEC and the computer/modem rails remain separately identified in the per-rail report.

The full pack-routing trial used narrower escape tracks and did not pass DRC. Those tracks and orphaned via fragments were discarded. A wide-polygon trial and an outer-layer 4 mm routing search did not establish the main battery-to-output path with the current placement and routing. In particular, CELL_MID, VBAT_RAW and FC_SW_VBAT still contain opens. The next layout decision is a wider dedicated corridor, coordinated local power-stage placement changes, or a separately qualified propulsion interconnect. Current and fault ratings remain unspecified.

Final KiCad 9.0.8 validation reports zero track-width, copper-clearance, short, ERC and parity findings. Other DRC findings and power opens remain. The candidate is for engineering review, with manufacturing and powered testing on hold.

[Per-rail widths and remaining endpoints](../../../validation/current/power_rebuild/rails.csv) · [Native DRC](../../../validation/current/power_rebuild/drc.txt) · [Power-stage engineering inputs](../../../validation/current/rev66/power_hold.md)

## Full-width pad approach trials

A 1.30 mm VBAT_FUSED reroute closed one additional connection without introducing a native finding. The revised route kept clearance for C5's ground connection. The full-width outer-layer trials found no legal pad approach to the Q11 raw-battery drain lands or the Q13 switched-output drain lands at the existing locations. The series midpoint and common source trials found no complete 4 mm outer-layer path. Layout changes and a verified current budget are needed to proceed with the main path. The candidate was kept closed in the PCB Editor.
