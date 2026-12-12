# HornetFly Rev66 engineering results

Baseline `baf236025ac885691854d8e7b0f022284546cfaa`. Native KiCad 9.0.8 executed ERC, all-track DRC and schematic-parity checks before and after the reconstruction.

| Check | Rev65 | Rev66 |
| --- | ---: | ---: |
| General DRC errors, excluding opens and parity | 206 | 192 |
| Native track-width findings | 199 | 186 |
| Source-measured undersized segments | 221 | 186 |
| Courtyard errors | 7 | 6 |
| Native warnings | 163 | 162 |
| Open connections | 86 | 83 |
| Held power and gate-control opens | 48 | 48 |
| Other open connections | 38 | 35 |
| ERC and parity findings | 0 | 0 |

## Routing checkpoints

| Work | Native errors | Native width | Opens | Relocations and verification |
| --- | ---: | ---: | ---: | --- |
| Rev65 baseline | 206 | 199 | 86 | Baseline geometry preserved in Git |
| H5 chassis bond and switched 3.3 V escape | 205 | 199 | 86 | R77 moved 0.32 mm north. Switched supply rerouted at its existing constraint and native continuity preserved. Nominal solid check clear. |
| SPI and UART local routes | 205 | 199 | 83 | No movement. One open closed each on SPI3_MOSI, SPI3_SCLK and OP_UART0_TX. Existing buses remain separate. |
| LiDAR power reconstruction and narrow segment trials | 200 | 194 | 83 | No movement. V_LIDAR fully reconstructed at the applicable 0.25 mm rule. Additional local width replacements preserved surrounding connectivity. |
| Overlapped-copper cleanup and final refill | 192 | 186 | 83 | No movement. Removed eight undersized trace objects already covered by same-net copper. Native connectivity and surrounding clearance retained. |

Rev66 made a single placement change. U2 placement and local rerouting were tested and rejected when radar power opened. The full SPI and Orange Pi I²C reconstructions were rejected when they reopened branches. An FC_RX5 reconnect violated circular Edge.Cuts and was reverted. The clearance-aware alternate did not yield a verified route. Full BEC and servo trials failed the required power routing geometry. The power stage remains held, even where an alternate route could reduce the marker count.

The final native report has no shorts, copper-clearance, board-edge, mask-bridge or keepout findings. Previously verified UART1 RX, airspeed supply, chassis ground, common ground and both USB service nets retained native continuity. USB impedance remains an independent qualification item. Native connectivity does not establish a current rating.

## Remaining non-width errors

| Conflict | Reason it remains |
| --- | --- |
| D5 / H6 | Midpoint-sense support is inside the H6 assembly envelope. Relocation changes a pad on the held CELL_MID circuit. |
| R56 / H6 | Accessory polarity LED support shares the held raw battery input. Review a new position with the battery copper layout. |
| F1 / H6 | Coupled to held VBAT_PROTECTED and VBAT_FUSED sizing and a provisional fuse footprint. Verify exact fuse and reflow envelope before moving it. |
| D7 / H6 | Protector land and fault-current airflow/copper interface require coordinated placement with the held protected supply. |
| U2 / H6 | The move cleared the courtyard and created V_RADAR and RADAR_1V8 opens. A local LDO escape redesign remains necessary. |
| U11 / H7 | Both the pressure sensor and cooling mount are fixed. Resolve with the actual pressure-port assembly and an independently approved mechanical decision. |

R77 remains DNP. Its assembled reference solid was translated in the Rev65 STEP by the measured PCB delta. OpenCASCADE reported no increase in intersection volume and approximately 0.525 mm to the nearest tested cooling/holder solid. This is a nominal CAD result. PCB outline, plated mounts, module and connector coordinates, held net copper, pad nets, population, stackup, DRC rules and existing L2 routes were compared to the baseline. The added In2.Cu copper stayed outside the existing midpoint planning band.

[Baseline DRC](baseline/drc.txt) · [Final DRC with parity](final/drc.txt) · [Final ERC](final/erc.txt) · [Width reconciliation and rule audit](rules_and_widths.md) · [Baseline opens](baseline/unconnected.csv) · [Final opens](final/unconnected.csv) · [Exact routing object counts and placement delta](layout_delta.json) · [Power-stage blockers](power_hold.md)

[Baseline congestion map](../../../docs/assets/rev66/regions-before.svg) · [Final congestion map](../../../docs/assets/rev66/regions-after.svg) · `HornetFly_Rev66_Grouped.step` (historical export)

Manufacturing and powered testing remain on hold.
