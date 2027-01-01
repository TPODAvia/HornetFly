# HornetFly BOM

[Open the workbook](HornetFly-NX.xlsx). **Purchase** shows each part with its picture and Russian and Chinese suppliers side by side. **Print** shows the parts to make.

- Check the model and pack size. Search links open a marketplace query. Comparison links show a possible fit only. Check availability and delivery before ordering.
- Enter the confirmed total and stock in the blue columns, including supplied hardware. Enter zero for no stock. **To buy** calculates the difference once both numbers are present. Resolve any **Hold** before changing its status.
- The four JST SH rows replace the single cable set in the [planning list](parts.csv). They cover 13 board ends. Count included cables once. Photos show example leads. Housing links exclude contacts and wire.
- Hover over a model for checks. Expand the grouped columns for image credits and NX references. The hidden NX evidence sheet retains the seat counts.

## Prices

The green unit price links to a supplier quote. The gray column converts that quote using the editable RUB per USD rate in L1. The initial [Bank of Russia rate](https://www.cbr.ru/currency_base/daily/?UniDbQuery.Posted=True&UniDbQuery.To=31.12.2026) is 83.0028 for 31 December 2026. A dash means no confirmed price. Prices are a planning snapshot and exclude shipping and import charges.

Hover over a price for the model or quantity basis. Propellers are priced per set. Insert and connector prices are per piece at the stated pack size or minimum. To buy rounds the 20-piece insert pack up to whole packs and applies the four connector minimums after subtracting stock.

The last two rows of Purchase show totals in USD and RUB for the full list, including any rows hidden by filters.

- **One aircraft** adds the rounded line costs using the planned quantity. It includes priced items on hold and excludes rows with a missing price or quantity. The count shows how many lines are included.
- **To buy** uses confirmed demand less stock. It excludes held rows, missing prices and incomplete quantities. The order total stays blank until at least one priced row has a calculated order quantity.

## References

[Supplier and photo sources](market-links.csv) · [Connector counts](harness.csv) · [Print list](prints.csv) · [NX references](nx-references.csv) · [Component documentation](../../electronics/datasheets/README.md)

**Print** uses saved NX previews. The tail root has a blank preview, so its row shows the frame assembly. The last two views use the corresponding STEP models under electronics/hornetfly_adapter/mechanical/parts. Check the current NX solids before printing.

## Baseline and quantity checks

Both branches reference the mechanical CAD at **a438963** on main. The R67 electronics branch retains an older CAD tree. Use the main snapshot for the assembly review. The grouped motherboard models predate R67 and do not establish updated clearances.

The initial list combines readable NX part references, seat labels, harness names, the [Rev05 equipment list](../../electronics/bom/HornetFly_Electronics_BOM_Rev05.xlsx) and owner selections. It is provisional. For example, the frame, camera and motherboard contain 8, 2 and 7 M2 × 5 seat labels respectively. Repeated assemblies and rotor hardware make their sum unsuitable as an order quantity. The ground transmitter, spare blower and loose CAD alternatives are excluded. The bare PCB and fitted components stay in the electronics BOM.

To reconcile quantities in Siemens NX, fully load HornetFly_assembly.prt in the intended arrangement and run [nx_counts.py](nx_counts.py) via Journal → Play. The journal writes a timestamped CSV in the home directory and counts unsuppressed assembly occurrences recursively. Check reference-only objects, embedded solids, purchased kits and variant selections manually. Avoid counting both a purchased assembly and its internal parts. The journal has been tested with a simulated assembly tree only.
