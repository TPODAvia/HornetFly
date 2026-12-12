# HornetFly six-layer engineering trial

**Incomplete. Do not fabricate, connect batteries or power this board.** Open hardware/HornetFly_Adapter.kicad_pro. Older four-layer notes and exports are historical references. The initial board is preserved in the separate HornetFly_Multilayer directory.

## Construction proposal

The nominal 1.60 mm stack has 70 µm copper on F.Cu and B.Cu, 35 µm on each of the four inner layers, 0.20 / 0.30 / 0.30 / 0.30 / 0.20 mm dielectric gaps and 10 µm masks. Fabricator approval, impedance and current capacity remain outstanding. Existing inner-layer power limits and all seven hardware restrictions extend to the new layers. In1.Cu retains the previous restricted signal exceptions, In2.Cu distributes power and carries some signals, In3.Cu carries new routes, and In4.Cu is a ground plane with no routed signals. After refill, both internal ground fills have one outline each, measuring 3874.49 and 4252.90 mm² respectively. That check does not establish return-path impedance.

## Native results

KiCad 9.0.8 reduced opens from 49 to 38. [Comparison](../../../validation/current/six/compare.txt) shows no net gained opens. [DRC and parity](../../../validation/current/six/drc.txt) show zero parity findings, six courtyard errors and 58 footprint library mismatches in addition to the opens. [ERC](../../../validation/current/six/erc.txt) is clean. H6 overlaps D5, R56, U2, F1 and D7 courtyards. H7 overlaps U11. Verify actual hardware envelopes before changing those constraints. No footprint positions, orientations, sides, pad nets or DNP settings changed. J2.1 and U1.19 use direct ground connections to address thermal spoke failures. Verify solderability.

The new copper connects PWM7, FC UART8 in both directions, FC boot, GPIO28, UART0 TX, both I²C branches at J32, the missing clock at U14, CELL1_POL_LED and PACK_VALID. Local changes include J26 fanout, audio lines, radar supply, LTE power key, SPI and the battery monitor escape. Moving SPI3_CS1 onto In3.Cu and shifting adjacent traces allowed both J32 I²C vias without opening VBAT_PROTECTED. Recheck SPI and I²C signal quality. Total clock and data copper across the complete I²C networks exceeds 200 mm each. Check bus capacitance and rise times. USB impedance remains unverified.

## Open work

See [all remaining endpoints](../../../validation/current/six/unconnected.csv) and [track and via inventory](../../../validation/current/six/paths.csv). The 27 power and gate gaps remain under engineering hold. Required inputs include the actual current profile, available fault energy, interconnect and thermal limits, copper and via process data and protection review. The [section samples](../../../validation/current/six/filled_sections.txt) show summed FC_SW_VBAT copper at x = 124 mm on In2.Cu declined from 9.80 to 8.84 mm. Samples do not establish continuous width or ampacity. No 140 A qualification is implied.

Eleven other gaps remain. J25 LTE RTS and CTS trial paths either broke protected supply copper or conflicted with the opposite servo and LiDAR escapes. J32 UART1 TX remains crowded against R56, radar routing and the battery pad. U23 ILM and U24 DVDT require clear access between support parts. BQ_MID_ISOLATED, CELL2_POL_LED and CELL_OK_CHAIN still need clearance around the converter and cell circuits. Both peripheral-enable gaps and SLEEP_ACTIVE need escape routing without cutting the midpoint fill. The constrained searches did not exhaust every placement and routing alternative. No physical, thermal or powered tests were performed.
