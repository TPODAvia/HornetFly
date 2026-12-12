# In1.Cu signal routing review

This project continues HornetFly_Control. Review only. Do not fabricate, apply power or use for flight.

[Connector and net status](../../../validation/current/in1/connector_status.csv) · [Native DRC](../../../validation/current/in1/drc.txt) · [ERC](../../../validation/current/in1/erc.txt) · [Inner copper view](../../../validation/current/in1/In1_Cu.pdf)

KiCad 9.0.8 reported 66 open connections after refill, down from 73. The 27 held power and gate connections remain unchanged. Other opens fell from 46 to 39. ERC and schematic parity reported zero findings. Six courtyard overlaps and 58 footprint library mismatches remain on the same objects as before. The native script still reports failure.

The two airspeed I²C nets now reach their isolation links. J4.36 fan tach, J4.11 and J4.13 UART2, and J26.5 FC TX5 have their required copper. R8–R11 remain DNP, so the interface links are electrically open as assembled. One of two servo feedback gaps was closed. Do not enable this converter. J25 controls and all four servo PWM signals still have opens. Trial routes in those corridors disconnected power copper, stranded ground, or split the inner ground fill.

The L2 rule permits the seven named nets along with the prior LTE crossover exception. A 0.20 mm minimum applies and the internal mounting rules cover both inner layers. The original 2,250 tracks and vias, including USB, SPI and I²S, remain unchanged. The new paths required 150 additional objects. U8.2 and J26.1 now have direct ground connections after thermal spoke loss. Check solderability. No footprint positions, populations or pad nets changed.

## Return path review

The common In1 ground fill retained one outline. It fell from 4,322.85 to 4,212.85 mm². The new routes include extended slots up to about 30 mm of L2 track per net. This can cause local return detours. The [ground projection screen](../../../validation/current/in1/reference_plane.txt) samples the existing priority track centerlines and records newly missing L2 copper. Projection alone cannot determine actual return current, especially on the rear layer where L3 is nearer. Review I²S, USB and coupling to converter feedback before acceptance. No impedance, thermal or powered tests were performed. The [sampled power sections](../../../validation/current/in1/filled_sections.txt) cannot establish current capacity.

The [remaining endpoint inventory](../../../validation/current/in1/unconnected.csv) is from the native DRC. Its disposition text is inherited from the earlier exporter. Use the actual endpoint records and [per-net lengths](../../../validation/current/in1/paths.csv) for the next routing pass.
