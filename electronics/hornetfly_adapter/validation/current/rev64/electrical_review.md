# Rev64 electrical review

Native schematic terminals and PCB pads define the topology. The CAD update synchronizes no-connect net identifiers for the two eFuse footprints, refreshes the embedded KiCad ground symbol, marks the external battery source for ERC and removes flagged wire stubs. The native schematic netlist has the same physical reference, pin and net tuples as the baseline.

## Routing release blockers

| Domain | Finding and outstanding input |
| --- | --- |
| Battery and propulsion | VBAT_RAW, CELL_MID, PACK_FET_SRC and FC_SW_VBAT carry or connect to the unqualified propulsion stage. The series midpoint carries pack current. Required inputs include the installed cells, load waveform, reverse or regenerated current, fault energy, permissible voltage drop, copper temperature and return-path sizing. The provisional inner trace rule is 8 mm and the trial midpoint lane is 5 mm before clearance and interruptions. No current limit can be assigned from that geometry. |
| Q11/Q13 and U18 | The design uses source-down package references and a discrete driver. Review pin 1–3 source, gate, drain and exposed-metal mapping against the exact package drawing. Confirm common source reference, bias, VGS clamp, inrush SOA, thermal coupling and default-off/inhibition behavior before any populated test. |
| U23/U24 and F1 | VBAT_PROTECTED, VBAT_SERVO_PROTECTED and VBAT_FUSED remain distinct. The TPS259470A family uses an RPW package and programmable current limiting. Recheck pin stacking, thermal land and stencil apertures, trip thresholds, timing, power dissipation, simultaneous load and upstream fault interruption on the actual part. |
| U3–U6 and U8/U9 | Confirm converter VIN and PGND loops, effective bias capacitance, quiet feedback, thermal lands, current limits, output settings and supply sequence. Neither the absolute maximum ratings nor catalogue load limits establish board capability. Qualify backfeed and powered-off injection for both load switches. |
| U14–U17 and R45/R46 | Preserve separate shunt input and load-side nets. Confirm each actual Kelvin sense route, reference and filtering. Verify monitored current against four-wire shunt measurements. Review BQ76905 isolated sense and cell-connection ordering, pack-level protection, I²C addresses and host-off behavior. |
| Chassis | Keep R77 DNP and preserve chassis isolation from operational ground. The route is a chassis bond for engineer review. Establish the allowable shield/bond resistance and mechanical contact behavior. |

For a trace, compare voltage-drop and thermal width using actual copper resistivity at operating temperature, R = ρL/(wt), ΔV = IR and P = I²R. Include solder joints, barrel plating and shared ground in the model. IPC-2152 requires the conductor location, copper, acceptable temperature rise and thermal environment. No operating-current or temperature-rise values were assumed.

[TI TPS25947](https://www.ti.com/lit/ds/symlink/tps25947.pdf) · [Infineon IQD005N04NM6SC](https://www.infineon.com/dgdl/Infineon-IQD005N04NM6SC-DataSheet-v02_02-EN.pdf?fileId=8ac78c8c914a3ac8019169effe56544b) · [TI LM74502](https://www.ti.com/lit/ds/symlink/lm74502.pdf) · [TI TPSM63610](https://www.ti.com/lit/ds/symlink/tpsm63610.pdf) · [TI TPSM828303](https://www.ti.com/lit/ds/symlink/tpsm828303.pdf) · [TI TPS22918](https://www.ti.com/lit/ds/symlink/tps22918.pdf) · [TI BQ76905](https://www.ti.com/lit/ds/symlink/bq76905.pdf) · [TI INA226](https://www.ti.com/lit/ds/symlink/ina226.pdf) · [IPC-2152 record](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=277660)
