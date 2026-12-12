# Propulsion copper study — unpowered layout review only

This checkpoint supersedes the older power-routing notes in this copy. The HornetFly_Power_Planes project is unchanged. No manufacturing or powered release. Gate control, sensing, protection inputs and regulator control remain incomplete. DNP states are unchanged. KiCad copper connectivity cannot establish current capability or switch operation.

## Main path

- CELL_MID connects J17.2 to J28.1 with front pad pours and a broad In2 strip. There are 15 and 8 through vias at its two ends.
- VBAT_RAW connects J28.2 to Q11 drains via front pours, two arrays of 12 and 10 vias and an In2 detour around existing protected rails and the blower cutout. Two more vias serve D6.1.
- PACK_FET_SRC connects the Q11 and Q13 source lands locally on F.Cu. FC_SW_VBAT connects Q13 drains to J29.2 over F.Cu and In2 with 36 vias. The [LM74502](https://www.ti.com/product/LM74502) control circuitry is incomplete. No switch bypass.
- J29.1 and J17.1 return through GND with new 14 and 11 via arrays respectively. A further ground stitch reconnects the U2 area. The common In1 reference was retained. No chassis bond was fitted.

I moved R67 and R69 2.8 mm left to clear the drain feed, reshaped the fused input pour, rerouted PERIPH_5V behind Q11 and used solid GND pad connections at J17, J29 and J24. Nominal STEP intersection checks found no new overlap at the two moved parts. Placement STEP includes DNP envelopes and excludes detailed copper. Physical clearances remain unqualified.

## Limitations

The pours expand into available space. This is a local optimization, without proof of a global maximum. The project still specifies 4 mm outer and 8 mm inner propulsion track review values. KiCad track rules do not measure zone necks. Several sections fall below those benchmarks. A zero track-width finding does not clear them.

The [section samples](../../../validation/current/power_rebuild/filled_sections.txt) give cross-cut position and summed filled copper span in mm by zone. The section axis is Y for distributions 145.95, 112 and 137.4 and X otherwise. These gross polygon spans exclude current crowding and do not subtract drill holes. They are not certified minimum widths. The J28 positive feed near Q11 measures about 2.18 mm at X=140. The L3 midpoint measures 12.15 mm at Y=100. Even an idealized uniform 12.15 mm wide, 35 µm thick, 42.8 mm long midpoint at 60 °C would have about 2.0 mΩ resistance, 0.28 V drop and 39 W dissipation at 140 A using 1.724e-8 Ω·m at 20 °C and 0.00393/°C. This is a scenario, not the resistance of the actual routed assembly. Terminations, vias, MOSFETs, return path and transient heating require separate qualification. A rated separate interconnect or a revised current envelope is still required.

## Native results

KiCad 9.0.8 after refill and reload. 209 to 203 opens. No new opens on other nets. 26 previously closed groups remain continuous. Remaining held opens are CELL_MID 4, VBAT_RAW 12, PACK_FET_SRC 2 and gate controls 9. Another 176 signal and support opens remain. Six courtyard errors and 58 footprint mismatch warnings persist, with zero ERC findings, parity discrepancies, shorts or clearance markers. [Native DRC](../../../validation/current/power_rebuild/drc.txt) and [rail endpoints](../../../validation/current/power_rebuild/rails.csv). The CSV reports segment lengths only. Zone-only connections show zero track length.
