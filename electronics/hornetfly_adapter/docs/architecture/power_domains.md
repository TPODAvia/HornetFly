# R67 power domains

The [R67 schematic](../engineering/repair-r67/schematic.pdf) shows the circuits available on the carrier. The [inspection population](../engineering/repair-r67/population.csv) leaves all battery-powered chains incomplete. See the [power review and hold points](../engineering/repair-r67/README.md) before changing any DNP flags.

| Path | Intended circuit when installed |
|---|---|
| Two individual cells | J17.1 common GND, J17.2 and J28.1 live CELL_MID, J28.2 VBAT_RAW. Both cell circuits must be physically disconnectable. |
| Propulsion | VBAT_RAW through Q11 and Q13 under U18 control to J29.2. Return is J29.1. Independent external pack protection and fuse required. No current rating. |
| Electronics | U23 to VBAT_PROTECTED, F1 to VBAT_FUSED, U3 to BEC_5V. J1 and C1/C2 are on this rail upstream of U8. |
| Host | BEC_5V through F2 and R45 to J4. OP_3V3 comes from the host. FC_5V is separate. |
| LTE, radar | U5 and R46 to modem BAT. U6 to V_RADAR and U2 to RADAR_1V8. |
| Servo | U24 and U4 to J10–J13. Independent lead protection required. |
| Expansion | U8 and U9 gate PERIPH_5V and PERIPH_3V3. R29 and R30 both stay open pending carrier verification. |
| Standby and monitoring | J30 open selects RUN. Reset can restore RUN. U14 has no pack current measurement or hardware gate control. TP12 is a VC0 fixture point. |
| Mounts | H1–H7 are isolated. Both R77 lands are isolated. Fitting it would make no chassis bond. |

The onboard propulsion route is retained for engineering evaluation by owner decision. This supersedes earlier separate-path recommendations for R67 layout scope only. The midpoint carries pack current. Connecting J28.1 to common GND would short cell 1.
