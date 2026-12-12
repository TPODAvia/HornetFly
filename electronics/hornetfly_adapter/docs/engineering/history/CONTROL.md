# Ordinary signal routing checkpoint

Unpowered prototype. This is a separate working copy of HornetFly_Signals. Current reports are in [validation/current/control](../../../validation/current/control). The signals directory retains the previous measurements.

| KiCad 9.0.8 check | Prior | Current |
|---|---:|---:|
| Ordinary and support connections open | 65 | 46 |
| High-speed priority group open | 0 | 0 |
| Power and gate hold | 27 | 27 |
| Total open connections | 92 | 73 |
| Other DRC errors, courtyard overlaps | 6 | 6 |
| Library mismatch warnings | 58 | 58 |
| ERC and schematic parity findings | 0 | 0 |

All 1,922 pre-existing track and via objects were preserved. 328 objects were added. There were no component moves or population changes. R4.2, U21.2 and C23.2 use direct ground connections after thermal spoke loss. Check solderability and ground via tenting, particularly by Q5. The final DRC and original DRC report the same violation types and object UUIDs outside the opens. The validation script returns a violation status.

See [net changes](../../../validation/current/control/paths.csv), [unconnected pairs](../../../validation/current/control/unconnected.csv), [native DRC](../../../validation/current/control/drc.txt) and [ERC](../../../validation/current/control/erc.txt). Use the native endpoints for diagnosis. The older CSV exporter's generic disposition text does not describe each routing attempt.

## Remaining work

The multilayer searches used the outer layers and L3, with L2 reserved for GND. Trial routes were checked after refill. Removed candidates cut supply pours, isolated existing ground, crossed fixed tracks or required excessive detours. The original power-zone boundaries remain in place. Actual fills change around tracks and vias. For example, the rejected PACK_OV candidate reduced the gross VBAT_RAW section at X 138 mm from 3.69 to 1.97 mm. The retained version restores 3.69 mm. The CELL_MID sample at Y 100 mm still decreased from 9.77 to 7.44 mm. [Section samples](../../../validation/current/control/filled_sections.txt) do not establish ampacity. Do not rely on prior voltage-drop estimates.

The [grid screen](../../../validation/current/control/grid_screen.csv) checks each remaining non-held pair independently on a 0.05 mm grid. A 1 means geometric reachability ignoring pours. A 0 means no path in this model with the fixed copper and pad obstacles. An endpoint count of zero can indicate grid alignment at a fine-pitch pad. The screen does not certify impossibility, manufacturability, suitable feedback geometry or simultaneous routability. In particular the U24 current-limit pin escaped on a shifted grid but the resulting route isolated its ground connection. Other candidates interrupted CELL_MID, FC_SW_VBAT, VBAT_FUSED or battery return paths. Additional routing needs coordinated changes to the congested channels, with renewed power and signal review.

No impedance, thermal, operating current, hardware safety or manufacturing qualification is implied. Do not apply power or manufacture.
