# Courtyard and footprint library repairs

KiCad 9.0.8 after refilling the board reports **three courtyard errors, zero warnings, zero opens, zero shorts, zero ERC findings and zero schematic parity findings**. Baseline was five courtyard errors and 58 footprint mismatch warnings.

## Changes

- Shifted U2 0.34 mm right. Moved the local V_RADAR trunk and the adjacent ground stitching via. The nominal STEP body gap to H6's Ø6 mm reserve is 0.714 mm.
- Shifted R56 +0.08 mm X and +0.15 mm Y and rotated it 8°. Adjusted its pad connections and nearby RADAR_1V8, PERIPH_3V3 and UART1 TX copper. The nominal STEP body gap to H6's reserve is 0.622 mm.
- Captured the 58 PCB-specific footprint assignments in 39 project-library variants, deduplicating identical saved definitions. Updated the corresponding schematic and BOM references. For example, the board variants retain the existing roundrect pad orientations and reference-label layers. The original library entries are still available. No footprint was replaced in place, and the variant copy operation changed no copper, placements, pad nets, models or population flags. The footprint mismatch check remains enabled. The [mapping](../../validation/current/drc_repair/footprint_variants.csv) is a synchronization record. Land pattern qualification remains separate.

The STEP in the DRC Repair commit contains both moved positions. The [current grouped assembly](../../mechanical/assembly/HornetFly_Sourcing_Grouped.step) includes subsequent component updates. The [solid comparison](../../validation/current/drc_repair/clearances.csv) found no positive-volume intersections with nearby checked solids. Mounting holes and their full hardware reserves are retained.

## Remaining courtyard errors

| Pair | Cause and constraint |
|---|---|
| H6–F1 | Fuse courtyard intrudes into the fastener reserve. Shifting the fuse left conflicts with the eFuse current-limit escape and existing fused power copper. Finalize the fuse package, then reroute the fuse and ILM area together. |
| H6–D7 | TVS courtyard intrudes into the reserve. Moving it left conflicts with the eFuse ILM via and fan trace. Trial reroutes introduced copper and drill violations and were discarded. |
| H7–U11 | The airspeed port reaches H7's hardware reserve. A trial shift exposed nearby trace and drill conflicts and was discarded. The selected screw, washer, tool access and installed hose envelope need verification before changing the mechanical design. |

See the [native DRC](../../validation/current/drc_repair/drc.txt), [native ERC](../../validation/current/drc_repair/erc.txt), and [layout changes](../../validation/current/drc_repair/layout_changes.txt). This remains an unpowered engineering prototype.
