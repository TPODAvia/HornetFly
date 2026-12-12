# Rev63 to Rev64 engineering comparison

| Measure | Rev63 / Rev62 hardware | Rev64 |
| --- | ---: | ---: |
| Footprints | 202 | 202 |
| Named nets¹ | 195 | 193 |
| Copper layers | 4 | 4 |
| Track segments | 2,390 | 3,145 |
| Vias | 310 | 436 |
| Routed segment length, mm | 4,621.353 | 6,435.314 |
| Board outline, nominal | 113 × 48 mm | 113 × 48 mm |
| Native DRC open connections | 314 | 89 |
| Native DRC errors² | 204 | 207 |
| Native DRC warnings² | 338 | 197 |
| Native schematic parity findings | 10 | 0 |
| Native ERC errors | 1 | 0 |
| Native ERC warnings | 146 | 0 |
| Moved footprints, connectors and mounting holes | — | 0 |

¹ Two orphaned PCB no-connect net identifiers for the eFuses were synchronized.

² General DRC findings are counted separately from opens and parity.

The native report lists 48 opens on held power-stage and gate-control nets and 41 on other nets. Each count represents a connection reported by KiCad.

| Selected net | Native open connections |
| --- | ---: |
| `OP_GPIO31_UART1_RX` | 0 |
| `ASPD_SUPPLY` | 0 |
| `CHASSIS_GND` | 0 |
| `GND` | 0 |
| `FC_USB_DP` | 0 |
| `FC_USB_DM` | 0 |
| `SPI3_SCLK` | 2 |
| `OP_I2C0_SCL` | 1 |
| `OP_I2C0_SDA` | 1 |

The machine-readable summary lists layer populations, zone fill area, segment widths, via counts and all open nets. Segment length sums include branches and are unsuitable as source-to-load resistance lengths. The 12 existing L2 LTE crossover segments were carried forward without authorizing additional L2 signal routes.

No propulsion current limit, rail drop, USB impedance or thermal improvement was established. The protection-stage design lacks the actual load waveform, reverse-current and fault-energy requirements. Manufacturer stackup and plating tolerances remain open. See the electrical and mechanical reviews for remaining checks.

[Routing summary](routing_summary.json) · [Native DRC](drc.txt) · [Issue dispositions](drc_findings.csv) · [Electrical review](electrical_review.md) · [Mechanical review](mechanical_review.md)
