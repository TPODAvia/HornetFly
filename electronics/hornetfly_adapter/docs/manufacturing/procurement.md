# Requesting the sourcing quote

Send the [updated RFQ archive](../../manufacturing/HornetFly_PCB_Components_Stencils_RFQ_Updated.zip) for quotation and design-for-manufacturing review. The requested scope is five bare boards, loose parts, separately quoted JST crimps, and one frameless stainless stencil per side. Assembly service is outside scope.

The [main purchasing list](../../bom/LCSC_Purchasing_BOM.csv) includes loose parts for support circuitry even when the KiCad design marks them DNP. It excludes the radar module U1, differential sensor U11, and removable module assemblies. Quote the two retained LTE socket strips per board. Quote the [evaluation-only components](../../bom/Component_Alternatives.csv) separately. Confirm exact parts, current stock, minimum quantities and packaging before an order.

The full PCB paste data and manual stencil data are separate. On the stencil copy, U1's 28 paste apertures are omitted. U11 and other ordinary through-hole pads have no stencil apertures. The retained LTE board-side sockets use SMT paste. The stencil includes nominal apertures on some DNP reference locations so it can be quoted for manual development. DNP placement and bench power remain subject to separate engineering approval.

Regenerate the BOM and package inputs with the [BOM generator](../../validation/scripts/generate_sourcing_bom.py) and [KiCad RFQ export script](../../validation/scripts/export_sourcing_rfq.sh). The prior [assembly-service RFQ](../../manufacturing/rfq/QUOTE_NOTES.md) is a historical scope. Its Gerbers predate the F2 update.
