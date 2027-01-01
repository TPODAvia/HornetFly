# HornetFly mechanical purchasing list

[Open the workbook](HornetFly-NX.xlsx) for one aircraft. Use the blue columns for **verified total demand** and stock on hand, including supplied hardware. Enter zero for no stock. The order column stays blank until both numbers are entered. Resolve items marked Hold and change their decision before ordering. The CSV files are the initial planning snapshot. Keep your filled workbook separately.

| List | What it covers |
|---|---|
| [Purchase](parts.csv) | Hardware, assemblies and items to confirm. Empty quantities are unknown. Check servo kits before buying horns or screws. |
| [Print](prints.csv) | Candidate printed parts and local solids. Export printable bodies to mechanical/3d_print after checking the active arrangement. |
| [Harness](harness.csv) | J1, J5–J13, J16, J26 and J27 in the NX electrical routing. Thirteen board ends with up to 65 SH contacts. This is a subset of the adapter accessory list. Avoid ordering twice. |
| [NX references](nx-references.csv) | Saved part references and counts of matching seat labels in each parent file. These can include inactive parts and omit repeated occurrences. |
| [Component documentation](../../electronics/datasheets/README.md) | Device data, module documentation and supplier cross-reference. |

## Baseline and quantity checks

Both branches reference the mechanical CAD at **a438963** on main. The R67 electronics branch retains an older CAD tree. Use the main snapshot for the assembly review. The grouped motherboard models predate R67 and do not establish updated clearances.

The initial list combines readable NX part references, seat labels, harness names, the [Rev05 equipment list](../../electronics/bom/HornetFly_Electronics_BOM_Rev05.xlsx) and owner selections. It is provisional. For example, the frame, camera and motherboard contain 8, 2 and 7 M2 × 5 seat labels respectively. Repeated assemblies and rotor hardware make their sum unsuitable as an order quantity. The ground transmitter, spare blower and loose CAD alternatives are excluded. The bare PCB and fitted components stay in the electronics BOM.

To reconcile quantities in Siemens NX, fully load HornetFly_assembly.prt in the intended arrangement and run [nx_counts.py](nx_counts.py) via Journal → Play. The journal writes a timestamped CSV in the home directory and counts unsuppressed assembly occurrences recursively. Check reference-only objects, embedded solids, purchased kits and variant selections manually. Avoid counting both a purchased assembly and its internal parts. The journal has been tested with a simulated assembly tree only.
