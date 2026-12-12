# Bill of materials

| File | Purpose |
| --- | --- |
| [Adapter BOM](Adapter_BOM.csv) | Current six-layer sourcing inventory |
| [Current purchasing BOM](LCSC_Purchasing_BOM.csv) | Loose parts RFQ, including DNP support circuitry |
| [Optional samples](Component_Alternatives.csv) and [separate crimp quote](JST_Crimp_Contacts_Separate.csv) | Excluded from the main quote subtotal |
| [External mating hardware](external_mating_hardware.csv) | Provisional external modules, cables and mating connectors |
| [Mechanical BOM](mechanical_BOM.csv) | Nominal mounting and cooling parts for design review |

The adapter inventory has 201 reference rows and 42 fitted flags. H7 is excluded. Reference designators, footprint IDs, PCB sides, listed STEP associations and fitted flags were checked against the current PCB. The MECH1 and MECH3 rows use the current Orange Pi and blower reference models.

The fitted count includes reference entries for solder lands and the removable LTE module. The quote BOMs specify 37 assembly placements without XM125 or 38 with it and exclude the removable LTE module. Relative model paths use the KiCad project in hardware/.

This inventory is for engineering and quotation. Part selection, mating hardware and population approval remain subject to review.
