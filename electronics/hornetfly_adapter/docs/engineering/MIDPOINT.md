# CELL_MID parallel copper on In3

The upper part of the midpoint path now has a parallel pour on In3.Cu. It connects the existing 15-via bank by J17 to nine new 0.60 mm diameter, 0.30 mm drill through vias between Y90.65 and Y91.95. All 24 via centers land in one filled In3 region of 112.32 mm². The new array transfers current back to In2 before the signal crossings. The new zone uses the same 3.60 mm minimum fill feature setting as the existing In2 midpoint pour.

The southern via bank and the central corridor still rely on the existing copper. Replicating the full corridor split the In3 pour and shifting the crossings directly to In4 conflicted with existing copper. The delivered board adds one zone and nine vias. Signals, placement, stackup and design rules are unchanged. Ground regions on In1 and In4 retained the same component count. The In1 ground area decreased by approximately 5.25 mm² at the new via clearances.

## 120 A screening estimate

A one-dimensional sheet estimate over Y85.5–90.5 uses sampled horizontal filled spans at 0.5 mm intervals and 35 µm nominal copper at 60 °C. With illustrative 25 µm plating and a 0.30 mm layer-to-layer transfer distance, this section falls from about 0.30 mΩ on In2 alone to about 0.18 mΩ with the parallel path, approximately 15 mV and 1.8 W less at 120 A. The estimate assumes current spreads across the sampled widths and shares evenly among vias. Current crowding, actual plating, pad spreading, heat and total pack-to-load resistance require independent verification. Copper reference [NIST Copper Wire Tables](https://nvlpubs.nist.gov/nistpubs/Legacy/hb/nbshandbook100.pdf#page=20). This remains an unpowered engineering prototype.

## Native validation

KiCad 9.0.8 reported zero opens, zero ERC findings and zero schematic parity findings after refill and save. The six H6/H7 courtyard errors and 58 footprint library warnings match the baseline by type and affected object. Native reports, copper views and section samples are under validation/current/midpoint. The existing mechanical STEP applies because the assembly placement is unchanged.
