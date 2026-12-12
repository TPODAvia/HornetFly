# Routing checkpoint after HornetFly_In1

**Unpowered review only. Do not fabricate, connect batteries or release for testing.** The previous mechanical exports remain placement references. This checkpoint changes copper.

KiCad 9.0.8 reported 53 open connections, down from 66. ERC and parity returned zero findings. Six courtyard errors and 58 footprint library warnings remain. There were no additional native violation categories. No footprint positions, orientations, sides, pad assignments or DNP settings changed. The rule change adds the selected In1 signal names. Width and clearance limits remain unchanged. U18 pad 2 uses a solid GND connection to avoid a starved thermal.

## Routing

Closed FC_PWM5, FC_PWM8, LTE_RESET, LTE_STATUS, LTE_FB, SENSOR_FB, SERVO_FB, PACK_OV and SERVO_EF_ILM. Closed one gap each on CELL2_POL_LED, AUX_EF_OV, OP_I2C0_SDA and OP_I2C0_SCL. These four networks remain incomplete. Local adjustments include the LTE, servo, peripheral and main rail breakouts, the I²C monitor branch, the LiDAR CS4 escape, ground stitches and the fan tachometer crossover.

[Native checks and measurements](../../../validation/current/routing/) include the [full open inventory](../../../validation/current/routing/unconnected.csv), [connector status](../../../validation/current/routing/connector_status.csv), [routing totals](../../../validation/current/routing/paths.csv), [prior object changes](../../../validation/current/routing/changes.txt), [DRC and parity](../../../validation/current/routing/drc.txt) and [ERC](../../../validation/current/routing/erc.txt). The disposition text in the inventory comes from the earlier audit script. Use the actual terminal pairs and current DRC as the connectivity record.

## Hold and review

27 battery and gate connections remain held for current, fault energy, thermal, interconnect and protection review. The other 26 include J23, J24, J25, J31, J32, servo, I²C, standby and protection support connections. Local searches encountered blocked 0.20 mm escapes, power pour cuts and isolated ground. These are outstanding layout tasks. No proof of physical impossibility is implied.

The [reference plane screen](../../../validation/current/routing/reference_plane.txt) shows one In1 ground outline with area reduced from 4212.85 to 4029.35 mm². Additional voids project beneath USB, SPI and audio segments. Review adjacent references, return currents and layer transitions before accepting this routing. Impedance and signal quality remain unverified.

[Sampled copper sections](../../../validation/current/routing/filled_sections.txt) are sums across the filled contours, not continuous minimum widths or current ratings. Moving a ground via to (148.32, 113.23) restored the CELL_MID sample at Y=112 to 8.37 mm from 2.54 mm in a rejected trial. Other sections decreased against the [baseline](../../../validation/current/in1/filled_sections.txt), including CELL_MID at Y=118 from 13.11 to 9.25 mm and PACK_FET_SRC at Y=100.75 from 5.26 to 4.48 mm. The power routing needs independent redesign and qualification. No 140 A capability is established.
