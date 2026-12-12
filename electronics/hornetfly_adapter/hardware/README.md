# Hardware design

The active design is **Rev62**. Open [HornetFly_Adapter.kicad_pro](HornetFly_Adapter.kicad_pro). This directory retains the project-relative library structure: `sheets/`, `footprints/`, `symbols/` and `3d/`. All original EDA and linked model files are unchanged in Rev63.

| Entry | Purpose |
| --- | --- |
| [PCB](HornetFly_Adapter.kicad_pcb) | Carrier placement, partial copper, mechanical keepouts |
| [Root schematic](HornetFly_Adapter.kicad_sch) | Hierarchical electrical design |
| [Design rules](HornetFly_Adapter.kicad_dru) | Project-specific copper and hardware constraints |
| [Schematic sheets](sheets/) | Editable subsystems |
| [3D library](3d/) | Linked package and module references |

The board is not manufacturing-ready. The silkscreen still carries R55 text; it was deliberately not changed during this documentation-only release. See the [PCB guide](../docs/hardware/pcb.md), [connector reference](../docs/hardware/connectors.md) and [validation status](../docs/testing/validation.md).
