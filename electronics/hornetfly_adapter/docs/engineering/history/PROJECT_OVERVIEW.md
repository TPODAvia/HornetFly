> Historical overview. See the [current project README](../../../README.md) for the latest layout and status.

# HornetFly Adapter

Open [HornetFly_Adapter.kicad_pro](../../../hardware/HornetFly_Adapter.kicad_pro) from the hardware folder. This is the six-layer DRC Repair layout.

- [Native validation](../../../validation/current/canonical/drc.txt) and [mechanical repair notes](../DRC_REPAIR.md)
- [Gerber and drill ZIP](../../../manufacturing/rfq/HornetFly_Gerbers_RFQ.zip)
- [Manufacturer quote package](../../../manufacturing/rfq/HornetFly_Manufacturer_RFQ.zip) with BOM, positions, stackup and pricing notes
- [Current STEP assembly](../../../mechanical/assembly/HornetFly_Sourcing_Grouped.step)
- [Adapter BOM](../../../bom/Adapter_BOM.csv)

Three courtyard errors remain. The export is for quotation and design-for-manufacturing review. The board remains on engineering hold.

**[DRC repairs](../DRC_REPAIR.md) · Three courtyard errors · Zero warnings · Unpowered review only.**

**[Mounting and footprint review](../MECHANICAL_REVIEW.md) · Five courtyard errors · Unpowered review only.**

**[In3 midpoint update](../MIDPOINT.md) · Zero opens · Six existing courtyard errors · Unpowered review only.**

**[Current six-layer In3 and In4 layout](IN34.md) · Zero opens · Six courtyard errors · Unpowered review only.**

**[Previous six-layer retry](RETRY.md) · 27 held opens · Six courtyard errors · Unpowered review only.**

**[Six-layer layout and validation](SIX_LAYER.md) · 38 opens · Six courtyard errors · Unpowered review only.**

**[Multilayer routing checkpoint](MULTILAYER.md) · 49 opens · Six courtyard errors · Unpowered review only.**

**[Prior routing checkpoint](ROUTING.md) · 53 open connections · Unpowered review only.**

**[In1.Cu signal routing review](IN1.md) · 66 connections open · Unpowered review only.**

**[Ordinary signal routing checkpoint](CONTROL.md) · 73 connections open · Unpowered review only.**

**[Prior signal routing checkpoint](SIGNALS.md) · 92 connections open · Unpowered review only.**

**Isolated mounting rings and wider power copper. See [current results](ISOLATED_MOUNTS.md). Unpowered engineering review only.**

<div align="center">

<img src="../../assets/logo.svg" alt="HornetFly" width="310">

# HornetFly Rev64

**Compact integrated avionics & companion computing platform**

[![Hardware](https://img.shields.io/badge/hardware-Rev64-475569)](../../../hardware/README.md) [![Documentation](https://img.shields.io/badge/docs-Rev64-e36b25)](../../README.md) [![Status](https://img.shields.io/badge/status-engineering%20prototype-orange)](../../testing/validation.md) [![CAD](https://img.shields.io/badge/CAD-KiCad%20%7C%20CadQuery-475569)](../../../mechanical/README.md)

[Hardware](../../../hardware/README.md) · [Mechanical](../../../mechanical/README.md) · [Documentation](../../README.md) · [BOM](../../../bom/README.md) · [Validation](../../testing/validation.md)

</div>

![HornetFly Rev66 CAD assembly, viewed from the flight controller side](../../assets/rev66/assembly.png)

*Rev64 nominal CAD assembly. This is a geometry-based illustration, not a photograph of a manufactured product. It includes provisional and DNP component envelopes.*

## Overview

HornetFly brings an Orange Pi Zero 3W Linux companion computer, MicoAir H743 V2 AIO flight controller, cellular module, sensor interfaces and dedicated power-management circuitry together on a compact custom carrier. Two independently editable mechanical housings share a centrifugal blower and leave the four outer case-mounting points free.

> [!WARNING]
> **Unqualified engineering prototype.** Rev66 reconstructs selected routes and resolves additional width and placement findings. Routing and power-stage qualification remain incomplete. See the [Rev66 native validation and remaining blockers](../../../validation/current/rev66/README.md).

## Design highlights

| Subsystem | Design intent |
| --- | --- |
| Linux computing | Orange Pi Zero 3W A733 companion module |
| Flight control | MicoAir H743 V2 AIO 35A reference module |
| Connectivity | SIM7600E-H carrier; Wi-Fi/Bluetooth via companion module |
| Peripheral interfaces | Dedicated sensor, expansion and service connections |
| Power management | Separate monitored power domains and provisional standby control |
| Thermal management | Shared centrifugal blower, FC suction holder and companion exhaust duct |
| Mechanical integration | Seven plated M3 carrier holes; four reserved for case, three for cooling |
| Design sources | Native KiCad project and standalone CadQuery duct generator |

## Hardware at a glance

| Parameter | Nominal design |
| --- | --- |
| Carrier board | 113 × 48 × 1.6 mm; R3 corners |
| Copper layers | 4 (F.Cu, In1.Cu, In2.Cu, B.Cu) |
| Mounting | Seven Ø3.2 mm plated holes; Ø5 mm copper lands |
| Port allowance | 0.30 mm per side; assumed slim mating plugs |
| Mechanical exports | STEP; independent Python/JSON source |
| EDA | KiCad 9 project format |
| Hardware baseline | Rev62 |

![Carrier PCB component side](../../assets/renders/hornetfly_carrier_top.png)
![Carrier PCB reverse side](../../assets/renders/hornetfly_carrier_bottom.png)

*Carrier-only views hide major plug-in modules and cooling housings; nominal component models remain visible.*

## System architecture

![HornetFly subsystem overview](../../assets/diagrams/system.svg)

Read the [architecture overview](../../architecture/overview.md) and [power-domain status](../../architecture/power_domains.md) for design boundaries and outstanding verification.

## Mechanical integration

![HornetFly CAD exploded view](../../assets/rev66/exploded.png)

*Exploded visualization of the Rev66 nominal assembly; offsets are illustrative, not assembly dimensions.*

The FC holder uses H5/H6; the Orange Pi exhaust duct uses H5/H6/H7. H1–H4 remain reserved for the external case. Both duct solids regenerate without the PCB or an imported STEP model.

![Cooling flow concept](../../assets/diagrams/cooling.svg)

The cooling concept is not a CFD result or measured thermal performance. See [mechanical design](../../mechanical/overview.md), [mounting](../../mechanical/mounting.md), [peripheral access](../../mechanical/tolerances.md) and [cooling](../../mechanical/cooling.md).

## Explore the project

| Path | Purpose |
| --- | --- |
| [hardware/](../../../hardware/README.md) | Editable EDA project, sheets, libraries and linked models |
| [mechanical/](../../../mechanical/README.md) | Independent source, individual STEP parts and full assembly |
| [bom/](../../../bom/README.md) | Electrical and mechanical inventory |
| [docs/](../../README.md) | Architecture, integration, assembly and validation guides |
| [validation/](../../../validation/README.md) | Current geometry evidence, audit scripts and native check entry point |
| archive/ | Preserved historical engineering records; not current instructions |

## Getting started

1. Open [`hardware/HornetFly_Adapter.kicad_pro`](../../../hardware/HornetFly_Adapter.kicad_pro) in KiCad 9 with the standard symbol and footprint libraries installed.
2. Inspect the `HornetFly_Rev64_Grouped.step` (historical export) in your CAD application, or review the [CAD source guide](../../mechanical/cad_development.md).
3. Review the [validation status](../../testing/validation.md) and [manufacturing hold](../../manufacturing/pcb.md) before considering any physical build.

## Development

See the [roadmap](../../project/ROADMAP.md), [changelog](../../project/CHANGELOG.md) and [contribution guide](../../project/CONTRIBUTING.md). Report issues using the repository templates. Changes to source geometry must be accompanied by updated evidence; documentation and visualizations are not qualification.

## Licensing and acknowledgements

A project-wide license has not yet been authorized. Source availability is not a grant of open-source reuse rights. Review [licensing and third-party provenance](../../project/LICENSE_STATUS.md) before redistribution. Manufacturer names identify reference modules; no endorsement is implied.
