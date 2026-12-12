# Power domains

The schematic separates the raw input, protected auxiliary and servo domains, FC domain and monitoring/control circuits. Standby and input-protection circuitry are provisional. Power paths and population flags must not be interpreted as rated, tested operating modes.

The current design includes independent input-protection elements, monitoring devices and a separate chassis reference. R77 is an optional unpopulated chassis bond. CHASSIS_GND is not a qualified load-current return path. The current native [input-protection](../../hardware/sheets/Input_Protection.kicad_sch), [power](../../hardware/sheets/Power.kicad_sch), [monitoring](../../hardware/sheets/Power_Monitoring.kicad_sch) and [standby](../../hardware/sheets/Standby.kicad_sch) sheets are authoritative.

The design must remain unpowered pending routing, ERC/DRC, independent electrical review, and safety qualification. See [power management](../hardware/power_management.md) and [validation](../testing/validation.md).
