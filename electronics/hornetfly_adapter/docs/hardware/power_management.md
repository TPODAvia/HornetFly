# Power management

The carrier includes provisional power protection, conversion, monitoring and standby circuit blocks. The schematic design is not a tested power system. The adapter BOM contains DNP candidates that must not be populated merely because a model is present in the assembly.

Review the native [power](../../hardware/sheets/Power.kicad_sch), [input protection](../../hardware/sheets/Input_Protection.kicad_sch) and [monitoring](../../hardware/sheets/Power_Monitoring.kicad_sch) sheets and the [BOM](../../bom/README.md). Independent review is required for protection coordination, ratings, thermal behavior, fault response, safe inhibition and power-domain interactions before any powered operation. Do not use the historical calculations as rated operating limits.

See [manufacturing hold](../manufacturing/pcb.md).

[Rev64 electrical review](../../validation/current/rev64/electrical_review.md) · [Routing strategy](routing_strategy.md) · [Stackup](pcb_stackup.md)

The [component substitution review](component_substitutions.md) documents the retained R25/R27 divider values and voltage bounds, the updated DNP fuse candidates and the local F2 land and routing changes.
