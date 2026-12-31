# HornetFly Adapter R66 | Board review, 31 December 2026

**NOT READY for fabrication, assembly, battery power or flight.** The three DRC errors are mounting conflicts. More serious issues concern the battery circuit, assembly choices and current measurement. Resolving the three markers alone would leave those issues in place.

[Annotated layout drawings](layout.pdf) · [KiCad DRC and parity](drc.txt) · [KiCad ERC](erc.txt) · [All 199 references and population flags](population-audit.csv)

Reviewed the saved [board](../../../hardware/HornetFly_Adapter.kicad_pcb), [root schematic](../../../hardware/HornetFly_Adapter.kicad_sch) and all 12 [child sheets](../../../hardware/sheets/) at repository revision `75b2c89` with the local project settings. No CAD changes, exclusions or waivers were made. The [Rev05 system architecture](../../../../datasheets/HornetFly_Electronics_Architecture_Rev05.docx) and [system BOM](../../../../bom/HornetFly_Electronics_BOM_Rev05.xlsx) describe earlier intent. Where they differ, the current netlist and layout establish what the adapter implements.

## What KiCad reports

| Check | Result |
|---|---|
| KiCad 10.0.9 ERC | 0 errors and 0 warnings across 13 sheets |
| DRC, saved fill and independent in-memory refill | Same 3 courtyard errors, 0 unrouted pads, no reported copper shorts or clearance violations |
| Schematic parity | 33 warnings, all field differences. No pin-to-net mismatch reported |
| Connectivity checks | No conflicting labels or orphan items found across the 13 sheets. No unintended single-pin nets reported by the hierarchy check |
| Inventory | 113 × 48 mm, 6 copper layers, 1.6 mm nominal, 2,851 track segments, 599 through vias, 15 plated component or mounting bores |

### The three errors in the PCB editor

All coordinates are in mm in KiCad's board frame. The figures below are **courtyard intrusions into a 3 mm radius screw reserve**, measured from exported courtyard outlines. They describe reserved assembly space. They do not measure loaded screw or component bodies. See [drawing 1](layout.pdf#page=1).

| Pair | Location and intrusion | Corrective action |
|---|---|---|
| H6 / F1 | Back, F1 at (137.50, 116.50). The courtyard reaches X 139.275 against H6's left limit of 139.000, an overlap of **0.275 mm**. | Correct the fuse lands first. Move F1 and reroute the nearby power and U23 current-limit connections as a group. |
| H6 / D7 | Front, D7 at (137.00, 117.50). Its right boundary is X 139.050, an overlap of **0.050 mm**. | Rework the TVS, ILM via and fan escape together. Keep the protection loop short. |
| H7 / U11 | Front, U11 at (205.35, 96.00). The port corner (209.75, 108.95) is 2.065 mm from H7 at (210, 111), an overlap of **0.935 mm**. | Check both hose and tool clearance against the actual fastener. Reposition the sensor or change the mount in both CAD systems. |

H6 is at (142, 117.5). Keep the Ø6 mm reserves until the installed hardware is proven. The [earlier mechanical study](../MECHANICAL_REVIEW.md) reported very small nominal gaps at H6 and interference at H7 using a reconstructed model. This review did not repeat that solid-body test. The three components are DNP in the default configuration, but their copper and future assembly envelopes remain.

F1's 2.10 × 3.00 mm lands have a 3.40 mm gap. The [Littelfuse 451 drawing, p. 4](https://www.littelfuse.com/assetdocs/fuse-451-and-453-datasheet?assetguid=533cd5cc-956c-4243-867f-6ab5a62f6ba1#page=4) calls for 1.96 × 3.15 mm with a 2.95 mm gap. F2 closely follows that drawing. F1 needs layout and solderability review even if the H6 marker goes away.

### Why there are 33 more messages

* **17 missing PCB MPN fields** on C1, C2, C27, J1, J2, Q1, Q2, R1–R9 and U11.
* **16 stale PCB descriptions** on C42–C45, R67–R76 and U23–U24. Each still says “Rev49 engineering prototype; DNP” while the schematic field is empty.

Use KiCad's **Update PCB from Schematic** preview to reconcile the fields after confirming the approved parts. Preserve the actual DNP attributes and the local footprint variants. Inspect the proposed changes before applying them. The descriptions are separate from population flags.

**Rule coverage is incomplete.** The [project settings](../../../hardware/HornetFly_Adapter.kicad_pro) contain only `Default` with 0.20 mm routing width and clearance. The global minimum track width, copper clearance and connection width are all 0.00 mm. The [custom rules](../../../hardware/HornetFly_Adapter.kicad_dru) use 19 width conditions across 10 named classes that are absent, including Battery Power, Propulsion Review and Orange Pi Power. Those conditions cannot enforce the intended widths. The narrowest exported track is 0.20 mm. A routed width default does not establish a minimum, and track rules alone do not check zone necks. Restore class definitions and net assignments from agreed load and fabrication limits. Verify the resolved classes, tap exceptions and filled copper before rerunning DRC.

## Critical before connecting cells

### 1. The propulsion path has no demonstrated safe rating

J17.2 and J28.1 put the series connection between the two cells on `CELL_MID`. It carries pack current even though it also feeds sense circuits. J28.1 is the live midpoint. **Connecting it to common ground would short the lower cell.** J28.2 goes through Q11 and Q13 to the bench-only J29.2 when the switch is fitted and enabled. Neither F1 nor U23/U24 is in that path. The schematic calls for an external pack fuse. Do not rely on the carrier for pack fault interruption.

The [project's 140 A scenario](../PROPULSION_WIDTH.md) sums four [35 A ESC channel ratings](https://micoair.com/en/docs/flight-controller/micoair743-aio-series/micoair743v2-aio-35a-manual). It is a stress case. Actual motor, cell and fault currents remain unknown. The following calculation uses the **current fill**, including the partial In3 improvement, instead of assuming a uniform 4 mm trace.

* The In3 midpoint pour ends at Y 92.302. For Y 93–114 the main path relies on In2, nominally 35 µm. At Y 114 the gross span is 3.50 mm. The 0.20 mm remote monitoring branches do not form another full-current path.
* Summing `ρ Δy / (t × total filled width at y)` every 0.01 mm over that 21 mm section gives **1.436 mΩ at 20 °C**. Halving the step changes the result by less than 0.001 mΩ. The calculation uses [annealed copper resistivity](https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular31.pdf#page=32) and optimistic uniform sharing. At 140 A that section alone gives approximately **0.20 V and 28 W**. This excludes the remaining copper, vias, contacts, switches, current crowding, temperature rise and return. It is a resistance estimate, not an ampacity test.
* [Infineon's Q11/Q13 datasheet](https://www.infineon.com/assets/row/public/documents/24/49/infineon-iqd005n04nm6sc-datasheet-en.pdf) gives 0.49 mΩ maximum per device under specified test conditions. Using that value illustratively gives another 19 W for the pair at 140 A. Actual gate drive, temperature and transient safe operating area need separate verification.

**Action.** Use a separately rated and protected propulsion interconnect including the series midpoint, disconnect, input, output and return, or establish a lower current envelope and qualify every section. Retain disconnect and reverse-polarity functions. Do not bridge the switch or use a direct ESC connection while leaving the series midpoint on the carrier. See the [project interconnect decision](../PROPULSION_INTERCONNECT.md).

### 2. Protection and standby cannot make an unprotected pack safe

The input sheet specifies 6.0–8.4 V. The following describes the proposed circuit **if the DNP parts were installed**.

| Evidence | Consequence and action |
|---|---|
| U14 BQ76905 pins 6/7 both go to GND. Pins 9/10 and 14 are NC. U18 enable comes from PACK_VALID through R57/R58 and can be pulled low by Q7. | U14 cannot measure pack current or independently turn off these switches. U19/U20 check polarity. They provide no specified per-cell discharge threshold. Require independent cell and pack protection, including a coordinated fault disconnect. |
| U14.8 TS is grounded and VC0 returns to ground through R47, with C32 to ground. | Neither pin has a deliberate wake source. Verify initial start and recovery from SHUTDOWN. Provide a datasheet-compliant wake path if U14 is expected to recover. [TI BQ76905 §§7.8.5, 8.2 and 8.3](https://www.ti.com/lit/ds/symlink/bq76905.pdf#page=47). |
| Nominal falling thresholds, ignoring input currents, are 1.14 × 4.01 ≈ 4.57 V for U18 and 1.09 × 4.60 ≈ 5.01 V for U23/U24. | Both are below 6 V and sense total voltage. An imbalanced cell can reach its limit earlier. Check tolerances, hysteresis and load sag. [TI LM74502 p. 5](https://www.ti.com/lit/ds/symlink/lm74502.pdf#page=5) and [TPS25947 p. 9](https://www.ti.com/lit/ds/symlink/tps25947.pdf#page=9). |
| U19/R55 and U20/R56 span the individual cells upstream of every disconnect. | At 3.7 V per cell and [Panasonic's typical 1.35 V LED drop](https://industry.panasonic.com/ap/en/products/control/relay/photomos/number/aqy221r2vy), each 270 Ω branch draws roughly 8.7 mA, or 209 mAh per day at constant voltage. The drains persist in sleep. Provide a true storage disconnect and a standby budget. |
| J30 open leaves RUN selected. With J30 closed, loss of GPIO drive lets R32 pull SLEEP_ACTIVE low. | The proposed switch can re-enable on a host reset. Sleep also removes fan power while U3, U5, the computer and modem can remain powered. Define reset, fault and cooling behavior. J30 is a bench control, never a safety interlock. |

### 3. The default assembly will not power the system

The exported netlist marks **138 of 199 references DNP**. The other 61 include test points, mounts and bare connection pads. These are intentional development holds. The default population leaves J28.2 alone on VBAT_RAW and J29.2 alone on FC_SW_VBAT. U18–U24, Q11/Q13, F1/F2, U3–U6 and U8/U9 are absent. There is no complete battery-to-host, modem, servo, radar, fan or FC supply chain.

**Never fit every purchasing line.** R29 connects V_RADAR to V_LIDAR and R30 connects PERIPH_5V to that same node. **Fitting both 0 Ω links ties about 3.19 V to 5 V**, risking damage to the radar and its supply. Neither is fitted by default. Keep both open until the carrier voltage is verified, then enforce at most one with an assembly variant or interlocked selector. An ohmmeter check between the two rails belongs in the unpowered inspection.

Create one reviewed population list per intended build. The [RFQ](../../../manufacturing/BOM/Purchasing_BOM.csv) includes 137 DNP references, and the [manual stencils](../../../manufacturing/Stencils/) have component tags for 137 DNP references including both links. U1 is marked for population but intentionally omitted from the front manual stencil. The RFQ has 64 data rows totalling 975 pieces, versus 67 and 985 in the [sourcing note](../../hardware/lcsc_only_review.md). It omits the U7 socket pair and the separate crimp line mentioned in the request. Reconcile the quote, paste data and placement outputs against the approved variant. The attached CSV is an audit, never an assembly instruction.

## High priority before the next layout

### 4. Separate the current-sense connections from the load current

The Power Monitoring sheet explicitly calls for Kelvin connections at the two 10 mΩ shunts. A Kelvin connection takes two separate, low-current measurement traces directly from the shunt terminals. [TI INA226 §9.1](https://www.ti.com/lit/ds/symlink/ina226.pdf#page=31) explains the error from including other copper.

* **U15 / R45, Orange Pi.** The F2-to-R45 path on OP_5V passes between via pairs through the 0.30 mm wide copper land of U15.10 (IN+). This puts the pad in the power path and includes copper beyond R45 in the measured drop. It is the PCB land that conducts the load, not the silicon.
* **U16 / R46, LTE.** IN+ branches near U5 instead of at R46.1. The load path from R46.2 to U7.19 passes through U16.9 (IN−). At X 180.397, a 0.35 mm wide F.Cu segment extends from Y 95.922 to 101.262. At 70 µm and 20 °C, that 5.34 mm alone contributes approximately **3.76 mΩ**, equivalent to 38% of the nominal shunt resistance. This is one contribution, not a calibrated total error. See [drawing 2](layout.pdf#page=2).
* **R45 land orientation.** With dimensions measured along and across the terminal axis, R45 uses 3.30 × 2.00 mm lands with a 2.20 mm gap. R46 uses 2.00 × 3.30 mm with a 3.50 mm gap. For the same WSLP2512R0100FEA, [Vishay's 7–10 mΩ row, p. 2](https://www.vishay.com/docs/30122/wslp.pdf#page=2) gives 1.65 × 3.68 mm and a 4.06 mm gap. R45 in particular has the long pad dimension along the resistor. Requalify both patterns and paste, then route the load between wide lands and bring IN± separately to the terminals.
* Bring bypass capacitors close to each monitor. U15.6 to C37.1 is about 5.0 mm and U16.6 to C38.1 about 8.0 mm by pad centres. Inspect the complete ground loops when placing the monitors beside the shunts.

### 5. Correct the regulator feedback and check the available power

* **U3 and U4.** R19/R20 and R22/R23 nominally set 5.016 V. The 15.8 kΩ timing resistors select 1 MHz. C10 and C16 are 22 pF directly across the 100 kΩ upper resistors. [TI TPSM63610 Table 7-1 and §8.2.1.2.6](https://www.ti.com/lit/ds/symlink/tpsm63610.pdf#page=24) list 22 pF for 5 V but specify a 4.99 kΩ series resistor when using the feed-forward capacitor. Neither branch has that resistor. The simple RC zero is about 72 kHz, below the same section's 200 kHz guidance for 1 MHz. Resolve the inconsistency with TI, provide a series-resistor option, and validate compensation before fitting either branch. No instability was measured.
* Check the 75 µF effective output capacitance in Table 7-1 for 5 V at this frequency after DC bias, tolerance and temperature. C15 is on the opposite face, roughly 32 mm from U4 by footprint origins, so only C13/C14 are nearby. Keep the high-frequency loop local. Reroute SERVO_FB and SENSOR_FB away from the inner ground layer if possible. Each changes layers twice.
* **U23/U24 input limits.** R71/R76 are 750 Ω. The [TPS25947 electrical table](https://www.ti.com/lit/ds/symlink/tps25947.pdf#page=9) gives 3.96–4.84 A, typical 4.452 A, before resistor tolerance. At 6 V and 3.96 A one branch has only 23.8 W input, less than 4.75 A at 5.016 V even at perfect efficiency. U3 feeds the Orange Pi and downstream converters together. Budget simultaneous host, LTE, fan, radar and expansion peaks. F1 at 6.3 A cannot be counted on to open during current-limited overload. Coordinate fuses, eFuses, inrush and actual fault energy separately.
* **Servos and peripherals.** J10–J13 each use one supply and one return contact. [JST SH is rated 1 A with AWG 28](https://www.jst.com/wp-content/uploads/2025/06/eSH.pdf#page=1). U24 limits aggregate input current and cannot protect a single stalled servo lead at 1 A. Verify individual stall/fault loads and add per-port protection or change connectors as required. Check the combined switched loads against [U8/U9's 2 A continuous rating](https://www.ti.com/lit/ds/symlink/tps22918.pdf).
* **U5/U6.** R25–R28 yield approximately 3.825 V and 3.190 V at a nominal 0.5 V reference. Confirm all downstream minimum and maximum voltages under load. [TI TPSM828303 §§6.3 and 7](https://www.ti.com/lit/ds/symlink/tpsm828303.pdf#page=5) specifies 12–200 µF effective output capacitance. Count the [actual modem board's BAT capacitance](https://files.waveshare.com/upload/8/89/SIM7600X_4G_Module.pdf) through R46 as well as C18/C19. Check startup, transmit droop and reverse feeding if other modem power sources are present.

### 6. Move the exposed vias or specify a qualified fill and cap process

The 599 nominal Ø0.30 mm plated via coordinates match the saved export within 0.001 mm. Intersecting their drill disks with the supplied front and back solder-mask Gerber polygons finds **nine distinct holes**. Two intersect component openings on both faces. This includes partial overlaps where the centre is outside the opening. The [fabrication specification](../../../manufacturing/PCB_Specifications.md) does not call out filled and capped vias.

| Via centre X, Y (mm) | Front | Back |
|---|---|---|
| 132.000, 119.772 | R70.2 | — |
| 146.185, 122.910 | — | J32.3 |
| 148.200, 114.960 | — | J4.39 |
| 166.087, 114.918 | — | J4.25 |
| 166.125, 98.000 | — | U4.14 |
| 170.094, 103.754 | — | C13.2 |
| 187.817, 101.750 | U14.6 | U3.21 |
| 188.517, 101.125 | U14.21 | U3.21 |
| 206.725, 102.207 | — | C28.2 |

Open holes can draw solder from joints. J4 and J32 are already in the default population. Move the holes outside the apertures with manufacturing tolerance, or agree on [filled and capped processing](https://jlcpcb.com/blog/five-via-finishes) and paste treatment with the chosen fabricator. Review exposed thermal pads separately. Ordinary tenting is insufficient where the aperture exposes the hole.

### 7. Restore the USB ground reference

FC_USB_DP and FC_USB_DM connect J27.5/.6 to J23.6/.7. Planar centreline lengths are 42.03 and 42.48 mm, with one via each and 0.20 mm tracks. The small length difference does not address the reference discontinuity.

On B.Cu at X 131.82 and 132.27, the pair loses adjacent In4.GND for approximately 8.76 and 9.11 mm respectively around Y 98–107. Both cross VBAT_RAW. At the layer transitions near (122.70, 120.99) and (123.58, 120.99), nearest ground vias are 6.65 and 7.26 mm away. Reroute over continuous ground, stitch the return near the transition, and confirm the differential geometry against the ordered stack and harness. This is a signal-integrity risk, not a measured USB failure. [TI high-speed layout guidance §2.4](https://www.ti.com/lit/an/spraar7j/spraar7j.pdf#page=6).

## Interface and assembly checks

| Block | Findings and next check |
|---|---|
| Host and FC | All 40 J4 positions and 18 J5/J26/J27 signal contacts appear in the netlist. FC_5V and OP_5V are separate. R10/R11 are correctly crossed but DNP, so the proposed UART2–UART5 link is open. Verify the actual harness orientation, power pins, pinmux and logic levels before closing the links. J27 carries USB data without its own ground pin. Provide a close return in the harness. |
| Fan | J1.1 uses PERIPH_5V after U8. The schematic's continuous-supply note and the C1/C2 bypass on BEC_5V disagree with that arrangement. TP1 alone cannot feed the fan with U8 absent. R3 intentionally isolates tach, R4 holds Q2 off and R6 pulls the host signal high. Confirm tach levels before fitting R3. R5 is conditional on an open-drain output. Resolve fan operation during standby and provide local bypass on the actual fan rail. |
| Radar | U1.15 WAKE_UP and U1.28 MCU_INT are NC. The standard [XM125 I²C Presence Detector protocol §2.3](https://developer.acconeer.com/download/xm125-i2c-presence-detector-user-guide-2/?tmstv=1755846364#page=7) needs these signals. Route them or confirm firmware that works without them. Verify the LGA module versus the earlier carrier concept and the installed RF clearance. |
| Airspeed | R7–R9 isolate supply, clock and data at J2. U11–U13 and local support parts are DNP. The saved PCB has a route to ASPD_SUPPLY through the optional link. Verify 5 V and bus levels at the FC branch, [U13 enable and supply sequencing](https://www.ti.com/lit/ds/symlink/tca9406.pdf), pull-ups and sensor port orientation. |
| LTE | R12/R13 are fitted links between UART7 and U7. Confirm the [exact Waveshare variant](https://www.waveshare.com/sim7600g-h-4g-module.htm?sku=24012), UART jumper settings, startup controls and powered-off injection. U7.19 receives V_LTE_SENSED. Verify socket registration, current rating and engagement. |
| LiDAR and expansion | J6–J9 share SPI3 with J19. R14–R18 start DNP. Check CS defaults, MISO release, VIO and startup mode on every carrier. SPI3_SCLK has 141 mm of total branched copper and 10 vias. Confirm edge quality with installed loads. R54 leaves J24.4 gimbal power open. Check J16 beeper polarity. |
| Shared I²C and sleep | R52/R53 are DNP. Confirm actual host pull-ups and bus rise time. SDA/SCL have approximately 203/205 mm total routing with 11/15 vias. J31/J32 and U1 can lose supply while host signals stay active. Verify off-state leakage and isolate if necessary. Check cable ESD protection on exposed service ports. |
| Mechanics and release data | All seven plated rings and both R77 lands are intentionally isolated. Installing R77 would not create a bond. The [old power description](../../architecture/power_domains.md) and [four-layer stackup page](../../hardware/pcb_stackup.md) are stale. The PCB and silkscreen say R66, root schematic R64, and several sheets R50. Align them before release and regenerate all fabrication and assembly outputs together. |

## Validation record and limits

The board has 202 footprint objects including mechanical items. The netlist has 199 references. KiCad exported 201 net records including NC entries. Konnect's aggregate audit completed on 13/13 sheets with no diagnostics or truncated findings. Its 12 error labels comprise 3 actual DRC errors, a configured-width warning against a generic JLCPCB baseline, and 8 rail decoupling flags. Many supporting capacitors are DNP, and some rails are upstream of a fuse. The 83 warnings include the 33 parity warnings, 31 missing part-number fields, 16 repeated pull-up/reset checks, two bulk-capacitance flags and coincident mechanical origins. These counts do not represent independent confirmed circuit faults. The project needs its own accepted fabrication rules and operating envelope.

The editor IPC connection was unavailable. The review used the saved files through KiCad CLI, Konnect, exported netlist and IPC-2581 geometry, plus existing Gerbers, drills and purchasing data. Repeated exports and native checks agreed apart from timestamps. The raw reports list ignored checks. Custom symbols use many passive pins, limiting ERC's ability to detect driver and power errors. Unsaved editor changes, purchased part fit, every custom footprint against its package drawing, actual impedance, dynamics, temperatures, fault behavior and external harnesses remain unverified. No hardware was powered.

Run from the adapter directory to reproduce the native checks without saving the board.

```bash
kicad-cli sch erc --severity-all -o /tmp/hornetfly-erc.txt hardware/HornetFly_Adapter.kicad_sch
kicad-cli pcb drc --severity-all --schematic-parity --all-track-errors --refill-zones -o /tmp/hornetfly-drc.txt hardware/HornetFly_Adapter.kicad_pcb
```

**Repair order.** First settle the pack protection and current envelope, power architecture and population variants. Then restore the rules, correct the feedback and shunt circuits, and reroute around the mounts, exposed drills and plane break. Finally rerun the native checks, inspect the new mask, drill and stencil overlays, verify physical fit and require an independent power and fault review before a controlled bench test.
