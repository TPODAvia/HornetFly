> **LCSC-only follow-up:** [Current revision and unresolved blockers](docs/hardware/lcsc_only_review.md). Earlier sourcing figures, retained resistor values and native validation below describe the preceding revision; they are historical where superseded. No non-LCSC procurement is authorized. Native KiCad validation was rerun on the current board.

# HornetFly Adapter

HornetFly is a six-layer carrier PCB for the Orange Pi companion computer, MicoAir flight controller, LTE module, and peripheral interfaces.

| Start here | File |
|---|---|
| Edit the design | [KiCad project](hardware/HornetFly_Adapter.kicad_pro) |
| Review the parts | [LCSC purchasing BOM](manufacturing/BOM/Purchasing_BOM.csv) |
| Inspect the mechanical assembly | [Seven-group STEP](mechanical/assembly/HornetFly_Sourcing_Grouped.step) |
| Review the quote scope | [RFQ ZIP](manufacturing.zip) and [procurement guide](docs/manufacturing/procurement.md) |
| Explore the design | [Documentation](docs/README.md) |
| Review recent repairs | [Component decisions](docs/hardware/component_substitutions.md) and [socket compatibility](docs/hardware/connector_compatibility.md) |
| Follow project history | [Changelog](docs/project/CHANGELOG.md) and [engineering history](docs/engineering/history/README.md) |

## Current status

KiCad 9.0.8 reports three courtyard errors involving H6/F1, H6/D7, and H7/U11. The saved design has zero warnings, unconnected pads, ERC findings, or schematic parity issues.

The board remains on engineering hold. The Gerber and assembly exports are for quotation and design-for-manufacturing review.

[Contribution guide](docs/project/CONTRIBUTING.md) · [Licensing](docs/project/LICENSE_STATUS.md)
