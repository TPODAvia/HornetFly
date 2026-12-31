# HornetFly Adapter R67 repair record

## Scope
**Given** by the request to fix the [R66 review](../docs/engineering/review-2026-12-31/README.md). Preserve Orange Pi, FC, LTE, fan, airspeed, radar, servo, expansion and monitoring interfaces where compatible with safe operation. Preserve the R66 baseline separately. This is a six-layer engineering revision.

## Rails
All currents below remain **hypotheses** pending measured continuous, peak, startup and fault envelopes. Project voltages from the R66 netlist and schematic are design targets.

| Supply | Source and nominal target | Constraint to resolve |
|---|---|---|
| VBAT_RAW | 6.0–8.4 V, 2S | External pack, disconnect, independent protection, fusing and harness ratings |
| VBAT_PROTECTED, VBAT_FUSED | U23 and F1 | 750 Ω ILM setting, 3.96–4.84 A before resistor tolerance |
| VBAT_SERVO_PROTECTED | U24 | Same ILM setting, validate stall and each lead |
| BEC_5V | U3, 5.016 V | Shared budget for host, fan, U5, U6 and U8 |
| OP_5V and sensed output | F2, R45 | Host transients, connector and fuse coordination |
| V_SERVO | U4, 5.016 V | Limit or protect each SH harness separately |
| V_LTE and sensed output | U5 and R46, 3.825 V | TX droop and total output capacitance |
| V_RADAR, RADAR_1V8 | U6, U2, 3.19 V and 1.8 V | Confirm module requirements |
| V_LIDAR | Selectable, disconnected | Confirm carrier before choosing link |
| PERIPH_5V, PERIPH_3V3 | U8 and U9 | Each switch rated 2 A continuous subject to thermal limits |
| OP_3V3 | Host | Pull-ups and source capability |
| FC_5V, FC_12V, GIMBAL_V | FC harness | Pinout, gimbal link and backfeed limits |
| FC_GPS_SUPPLY, ASPD_SUPPLY, ASPD_3V3 | FC branch and U12 | Confirm 5 V and bus voltage |

## Fab
**Hypothesis** on 31 December 2026. Preserve 0.20 mm track and spacing, 0.30 mm drill, 0.50 mm minimum via land and 0.25 mm hole spacing from existing project geometry. Require qualified filled, planarized, copper capped vias wherever mask overlaps drill. Confirm fab, plating, tolerances, material and capability before order.

## Stackup
**Given** by R66 board. 1.6 mm nominal, six layers, 70/35/35/35/35/70 µm copper. In1 and In4 mainly GND, In2 and In3 mixed power and routing. Supplier stack and controlled USB impedance unconfirmed.

## Mechanical
**Given** by board. Preserve 113 × 48 mm perimeter, all seven mounting centres, 6 mm screw envelopes and external header registration. **Hypothesis** for hose clearance, assembled height, enclosure and driver access pending a physical fit check.

## Environment
**Hypothesis** for airflow, vibration, humidity, ESD and temperatures pending a test specification. No flight release.

## Compliance
**Hypothesis** pending EMC, safety and radio requirements and enclosure tests.

## Assembly
**Hypothesis** for double-sided reflow with selective hand assembly. Confirm shop, stencil, joint inspection, via process and module engagement.

## Test
**Hypothesis** pending independent power review, calibrated loads and a fixture. Isolated supply, current limited bring-up in stages, no motors or cells. Check start, fault, reset, sleep, bias, thermal rise and signaling before enabling options.

## Departures
The original assembly and purchasing files belong to R66. No rule waiver or change to the mechanical envelope is authorized by this record.

## Owner update and R67 decisions

The owner identified two EVE 30PL 18650 cells, EMAX Silver Swallow ES9052MD 5.5 g servos and four DJI Mini 3 Pro motors. The existing series wiring implies 2S1P. Four simultaneous servos are a screening case based on four connectors. Propeller, ESC settings, real currents, independent pack protection, enclosure and thermal limits have not been confirmed. Retain the full onboard propulsion path for eventual load tests. It has no qualified current rating.

The [repair record](../docs/engineering/repair-r67/README.md) defines the inspection population and all release holds. For this layout the fill and cap requirement applies to every Ø0.30 mm plated via. Quoting assumptions and probe access require independent confirmation. The sibling hardware directory supplies shared 3D assets through the 3d symlink. Open R67 in KiCad 10.
