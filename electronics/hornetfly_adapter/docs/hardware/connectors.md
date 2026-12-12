# Connector reference

The following inventory is extracted from the Rev64 native PCB. It describes **carrier pads and PCB net names**, not verified external connector pinouts or cable compatibility. Connector families and port envelopes must be checked against the exact purchased hardware.

![Carrier connector positions](../assets/diagrams/connectors.svg)

[Download the PCB-derived connector pin table](connector_pinout.csv). Origin coordinates in this table describe the footprint origin, not individual pad centers.

| Reference group | Interface description |
| --- | --- |
| J1 | Blower reference interface |
| J2 | FC I²C tee reference |
| J4 | Companion module GPIO interface |
| J5, J26, J27 | FC harness reference |
| J6–J9 | Sensor carrier interfaces |
| J10–J13 | Peripheral connections |
| J16 | Finder reference |
| J19, J22, J23 | Additional peripheral/service interfaces; consult schematic |
| J24 | Gimbal reference |
| J25 | Modem service reference |
| J31/J32 | Expansion interfaces |

Exact current labels and DNP flags are in the [PCB](../../hardware/HornetFly_Adapter.kicad_pcb) and [BOM](../../bom/Adapter_BOM.csv). Native module connectors are distinct from the adapter connectors. See [peripheral clearance](../mechanical/tolerances.md) for access geometry.
