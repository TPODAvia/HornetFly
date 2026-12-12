# Rev64 unresolved issues

The native DRC remains open. See the [complete report](drc.txt) and [routing summary](routing_summary.json) for each finding and open connection. Power domains waiting for measured electrical requirements remain unqualified. The midpoint routing experiments did not establish an uninterrupted conductor at the provisional width through the populated mid-board region. A broader power-routing redesign or alternate propulsion interconnect would require a separately agreed electrical and mechanical review.

Existing footprint library and courtyard differences require per-part approval before assembly. The manufacturer must review minimum copper and mask clearance at the fine-pitch packages and actual etched spacing for 70 µm copper. The native diagnostics remain active. Where an assembly or release verification is incomplete, all affected functions remain on hold.

[Electrical review](electrical_review.md) · [Mechanical review](mechanical_review.md)

## Current native findings

KiCad 9.0.8 reports 89 open connections, 199 track-width errors, eight courtyard errors and 197 warnings. The largest width finding group is the BEC_5V distribution. Next review the servo, LiDAR and airspeed rail widths against population, verified load and escape geometry. The connected airspeed repair still has width findings. UART1 RX, chassis and the two USB service nets have zero native opens. Shared SPI and Orange Pi I²C remain incomplete.

The original 12 L2 LTE track segments remain. The filled L2 ground zone is one native outline at 4,287.820 mm², and KiCad reports no GND opens. This confirms filled connectivity. It leaves local return impedance and high-frequency plane behavior open.

[Baseline to final comparison](engineering_comparison.md) · [Individual KiCad findings](drc_findings.csv)
