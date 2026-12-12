# Troubleshooting the design files

| Symptom | Review |
| --- | --- |
| Missing model in KiCad | Keep the complete hardware directory together; check `${KIPRJMOD}/3d` and project-local library tables. |
| CAD regeneration fails | Use CadQuery 2.8 and keep fixed_clearances.json beside the generator. |
| Duct is displaced | Use the correct local-coordinate STEP in KiCad; assembly-coordinate STEP is for standalone CAD. |
| A plug does not fit | Check actual overmold, latch and insertion direction; nominal clearances are not measured. |
| Old mounting pattern in a report | Historical reports predate H7 plating; use current mounting guide. |
| ERC/DRC violations | Expected unresolved design work; do not suppress violations or interpret the project as ready for fabrication. |

See [CAD development](../mechanical/cad_development.md) and [validation](../testing/validation.md).
