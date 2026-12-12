# HornetFly Adapter

HornetFly is a six-layer carrier PCB for the Orange Pi companion computer, MicoAir flight controller, LTE module, and peripheral interfaces.

| Start here | File |
|---|---|
| Edit the design | [KiCad project](hardware/HornetFly_Adapter.kicad_pro) |
| Review the parts | [Adapter BOM](bom/Adapter_BOM.csv) |
| Inspect the mechanical assembly | [STEP model](mechanical/assembly/DRC_Repair.step) |
| Request a quote | [Manufacturer quote package](manufacturing/rfq/HornetFly_Manufacturer_RFQ.zip) or [Gerber and drill ZIP](manufacturing/rfq/HornetFly_Gerbers_RFQ.zip) |
| Explore the design | [Documentation](docs/README.md) |
| Review recent repairs | [DRC repair notes](docs/engineering/DRC_REPAIR.md) |
| Follow project history | [Changelog](docs/project/CHANGELOG.md) and [engineering history](docs/engineering/history/README.md) |

## Current status

KiCad 9.0.8 reports three courtyard errors involving H6/F1, H6/D7, and H7/U11. The saved design has zero warnings, unconnected pads, ERC findings, or schematic parity issues. [DRC report](validation/current/canonical/drc.txt) · [ERC report](validation/current/canonical/erc.txt)

The board remains on engineering hold. The Gerber and assembly exports are for quotation and design-for-manufacturing review.

[Contribution guide](docs/project/CONTRIBUTING.md) · [Licensing](docs/project/LICENSE_STATUS.md)
