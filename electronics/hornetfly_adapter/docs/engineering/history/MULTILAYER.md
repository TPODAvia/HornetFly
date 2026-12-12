# Multilayer routing checkpoint

**Incomplete. Do not fabricate, connect batteries or power this board.** Use the hardware directory and the [current KiCad report](../../../validation/current/multilayer/drc.txt). Earlier records describe earlier layouts. Mechanical exports are placement references only.

KiCad 9.0.8 found 49 open connections across 28 nets after refill, down from 53. Six additional errors and 58 warnings remain. [ERC](../../../validation/current/multilayer/erc.txt) and schematic parity returned zero findings. [Net comparison](../../../validation/current/multilayer/compare.txt) shows no increase in opens on any net. These checks do not qualify the design.

## Changes retained

* AUX_EF_OV and SERVO_EF_OV now reach the eFuse inputs. Adjustments include SPI3_SCLK, AUX_EF_EN, AUX_EF_DVDT, OP_3V3, PERIPH_5V and C42 grounding.
* FC_LED_PWM11 joins J27.2 and J23.4. FC_PWM6 joins J5.4 and J11.3. Local escapes changed near ASPD_SDA_FC, TACH_RAW and I²S DOUT. J1.3 now has a solid ground connection. Verify solderability.
* In1.Cu track permissions expanded for AUX_EF_EN, FC_LED_PWM11 and FC_PWM6. Existing width, keepout and spacing thresholds remain. [Object comparison](../../../validation/current/multilayer/changes.txt) found no footprint pose, DNP or pad net changes.
* FC_PWM6 spans 146.146 mm of segments and eight vias. It needs return-path and noise review. Shorter trial paths interrupted power copper. The [reference plane](../../../validation/current/multilayer/reference_plane.txt) retained one filled outline but declined from 4029.35 to 3887.21 mm². Review plane slots and coupling under USB, SPI and audio. No impedance verification was performed.
* Check the new ground via at (134.92, 109.02) near C42. Its nominal annulus edge lies about 0.005 mm from the pad. Confirm mask registration, tenting and wicking before accepting this breakout. A trial relocation violated copper clearance.
* [Filled sections](../../../validation/current/multilayer/filled_sections.txt) show front VBAT_RAW aggregate copper at x = 137 mm fell from 9.27 to 8.70 mm. These sections do not measure continuous neck width. No 140 A rating is established.

## Outstanding work

[Open endpoints](../../../validation/current/multilayer/unconnected.csv) list 27 input-stage and gate opens and 22 other gaps. Use the native endpoint list as authoritative. Generated routing suggestions are inherited planning notes. The power stage still requires load and fault profiles, interconnect and protection design, plated copper and temperature limits, and independent approval. Keep bench shutdown and unqualified stages inhibited.

The last constrained search could not escape both ends of several fixed connector and IC breakouts. This does not prove routing impossible. A [rejected trial](../../../validation/current/multilayer/rejected_trial.txt) connected PACK_VALID, CELL1_POL_LED and two PERIPH3_EN gaps but broke three ground connections, CELL_MID, FC_SW_VBAT and VBAT_PROTECTED and left a dangling ground via. Reconstruct the surrounding routes before retrying.

H6 overlaps D5, R56, F1, D7 and U2 courtyards. H7 overlaps U11. The latter pair has fixed positions. Resolve the physical envelopes and approve any necessary placement or package changes before accepting the layout. No mechanical clearance or footprint library warning was waived. No physical fit, load, thermal or powered tests were performed.
