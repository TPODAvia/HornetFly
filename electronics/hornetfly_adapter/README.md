# HornetFly Adapter

**R67 is an inspection revision on engineering hold.** Open the [R67 KiCad 10 project](hardware-r67/HornetFly_Adapter.kicad_pro). Its saved and refilled boards pass ERC, DRC and schematic parity checks. The default assembly cannot power the aircraft. Keep cells and motors disconnected.

| R67 | Files |
|---|---|
| Review corrections and remaining risks | [Repair record](docs/engineering/repair-r67/README.md) · [Annotated layout](docs/engineering/repair-r67/layout.pdf) · [Schematic PDF](docs/engineering/repair-r67/schematic.pdf) |
| Inspect the design | [PCB](hardware-r67/HornetFly_Adapter.kicad_pcb) · [Schematic](hardware-r67/HornetFly_Adapter.kicad_sch) · [Design inputs](hardware-r67/design-intake.md) |
| Check population | [All references](docs/engineering/repair-r67/population.csv) · [Inspection BOM](docs/engineering/repair-r67/inspection-bom.csv) · [DFM constraints](docs/engineering/repair-r67/dfm-only/README.md) |
| Verify the snapshot | Run `python3 docs/engineering/repair-r67/verify.py` from this directory |
| Review power and fabrication | [Power domains](docs/architecture/power_domains.md) · [Stackup](docs/hardware/pcb_stackup.md) |

The [R66 project](hardware/HornetFly_Adapter.kicad_pro) and [original audit](docs/engineering/review-2026-12-31/README.md) are retained for comparison. The manufacturing directory, grouped mechanical assembly and earlier procurement documentation describe prior work. Do not use them to order, assemble or qualify R67. LCSC remains the only approved sourcing channel. No order has been authorized.

[Documentation](docs/README.md) · [Changelog](docs/project/CHANGELOG.md) · [Contribution guide](docs/project/CONTRIBUTING.md) · [Licensing](docs/project/LICENSE_STATUS.md)
