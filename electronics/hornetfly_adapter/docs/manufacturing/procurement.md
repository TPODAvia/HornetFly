> **LCSC-only follow-up:** [Current revision and unresolved blockers](../hardware/lcsc_only_review.md). Earlier sourcing figures, retained resistor values and native validation below describe the preceding revision; they are historical where superseded. No non-LCSC procurement is authorized. Native KiCad validation was rerun on the current board.

# Requesting the sourcing quote

Send the [updated RFQ archive](../../manufacturing.zip) for quotation and design-for-manufacturing review. The requested scope is five bare boards, loose parts, separately quoted JST crimps, and one frameless stainless stencil per side. Assembly service is outside scope.

The [main purchasing list](../../manufacturing/BOM/Purchasing_BOM.csv) includes loose parts for support circuitry even when the KiCad design marks them DNP. It excludes the radar module U1, differential sensor U11, and removable module assemblies. Quote the two retained LTE socket strips per board. Confirm exact parts, current stock, minimum quantities and packaging before an order.

The full PCB paste data and manual stencil data are separate. On the stencil copy, U1's 28 paste apertures are omitted. U11 and other ordinary through-hole pads have no stencil apertures. The retained LTE board-side sockets use SMT paste. The stencil includes nominal apertures on some DNP reference locations so it can be quoted for manual development. DNP placement and bench power remain subject to separate engineering approval.

