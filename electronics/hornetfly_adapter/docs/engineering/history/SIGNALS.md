# Signal routing checkpoint

Unpowered engineering review only. The original HornetFly_Isolated_Mounts project remains separate. Current results supersede the signal status in the previous power reports.

KiCad 9.0.8, zones refilled, schematic parity and all track errors included. See [native DRC](../../../validation/current/signals/drc.txt), [ERC](../../../validation/current/signals/erc.txt), [per-net lengths and counts](../../../validation/current/signals/paths.csv) and [remaining endpoints](../../../validation/current/signals/unconnected.csv). Use the CSV for endpoints only. Its generic engineering disposition text comes from the earlier Rev66 script.

| Native result | Original | Signal pass |
|---|---:|---:|
| Unconnected pairs |203|92|
| Priority group opens |36|0|
| Held power and gate opens |27|27|
| Other opens excluding priority |140|65|
| Courtyard errors |6|6|
| Library mismatch warnings |58|58|
| ERC / parity findings |0 / 0|0 / 0|

The routing pass locked the USB geometry first, then routed SPI3, LiDAR controls and I²S using a multilayer grid search with negotiated congestion. Ordinary signals followed. Trials that cut existing power links or stranded ground islands were rejected. There are no added signal tracks on L2. Remaining paths include FC interfaces, UART, LTE service, I²C, monitor and converter controls. Routing these through the remaining space without disrupting the power pours or ground connectivity was unsuccessful. This does not establish physical impossibility. No footprint positions, DNP flags, schematic connections, rules or mounting bonds changed.

Local FC_5V and OP_3V3 tracks changed at their existing widths to clear USB and the U9 ground connection. Ground stitching and selected direct GND pad connections restore return paths where thermal spokes no longer fit. Check solderability. Power pours retain their outlines but signal clearances reduce actual filled copper. Compare the [current sections](../../../validation/current/signals/filled_sections.txt) with the [original](../../../validation/current/power_rebuild/filled_sections.txt). For example the L3 FC_SW_VBAT gross section at X 130 mm fell from 11.20 to 7.46 mm. These samples do not establish effective resistance or current capacity. Do not reuse previous voltage-drop estimates or apply 140 A.

USB D+ and D− have 42.026 and 42.482 mm of track with one via each. The 0.456 mm difference excludes vertical travel. Verify impedance, plane transitions and harness before use. SPI clock has 140.745 mm of total branched copper and ten vias. I²S BCLK has 86.688 mm and four vias. Review branch delay, return paths, timing, edge rates and termination before qualification. No signal-integrity simulation, hardware measurement or powered validation has been performed.
