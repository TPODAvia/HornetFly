# HornetFly Rev65 engineering validation

Baseline commit `68fdadc5c555261a1eb0a98bd7bf2b55dbba2e5d`. Native KiCad 9.0.8 validation includes ERC, DRC, all-track reporting and schematic-to-PCB parity. The baseline was captured and categorized before editing the native PCB.

| Check | Rev64 | Rev65 |
| --- | ---: | ---: |
| Native DRC errors, excluding opens and parity | 207 | 206 |
| Native DRC warnings | 197 | 163 |
| Native reported width findings | 199 | 199 |
| Direct width-rule inventory, undersized segments | 301 | 221 |
| Courtyard conflicts | 8 | 7 |
| Silkscreen text-height findings | 33 | 0 |
| Via and track dangling warnings | 106 | 105 |
| Footprint-library mismatches | 58 | 58 |
| Native open connections | 89 | 86 |
| Held power and gate-control opens | 48 | 48 |
| Other open connections | 41 | 38 |
| ERC errors / warnings | 0 / 0 | 0 / 0 |
| Schematic parity findings | 0 | 0 |

KiCad exposed 199 width findings on both boards. The independent geometry scan compares every eligible segment against the nominal project and custom review minima. It exposes additional narrow copper not listed in these native reports. The scan is a width inventory. Native DRC remains authoritative for clearances, mask, constraints, connectivity and parity. The wider segments still require current and thermal qualification where applicable.

The categorized tables record every native error and warning. Provenance matches by object identity first, then by native item description and location within the rounding precision. An unmatched finding may reflect new routing, a changed object identifier or geometry, or a finding absent from the reported Rev63 set. Track proximity names provide context and do not assign ownership of a distributed net.

The constrained routing pass reduced opens on `OP_GPIO12_I2S_BCLK`, `RADAR_EN` and `SLEEP_ACTIVE` by one each. Every Rev64 net with zero opens retained zero opens. Comparison also confirmed the held copper objects, L2 crossover tracks, connector pad assignments and DNP flags. Native DRC confirmed zero reported shorts, copper clearances, edge clearances and prohibited keepout crossings on the final board. Trace widening and silkscreen fixes were screened for those regressions.

[Baseline categorized findings](baseline/categorized_drc.csv) · [Final categorized findings](final/categorized_drc.csv) · [Baseline opens](baseline/unconnected.csv) · [Remaining opens](final/unconnected.csv) · [Native ERC](final/erc.txt) · [Native DRC](final/drc.txt)

## Placement and mechanical review

C4 moved from (146.50, 118.50) to (146.75, 118.60) mm, on the same side and at the same angle. The movement frees the H6 mounting courtyard and preserves the 1.8 V radar LDO output connection. All other footprint positions, orientations, connector locations and mounting positions match Rev64. Nominal STEP intersection checks for the translated C4 showed no increase in intersecting solid volume. The nearest tested cooling/holder solid is approximately 0.762 mm away in the model. Confirm physical solder and hardware variation during mechanical qualification.

R77 trial moves cleared H5 in the courtyard check and introduced contact with PERIPH_3V3. U2 trial moves interacted with its local radar supply escape and some exceeded solder-mask or clearance constraints. Both remain at their original positions. H6 conflicts with D5, R56, D7, F1 and U2 remain. Moving held power parts would change power path and assembly assumptions. H7's conflict with U11 remains because its pressure-port and mounting positions are fixed. Candidate component relocations require compatible local fanout and physical clearance.

[Placement changes](placement_changes.csv) · [C4 modeled clearance](c4_collision_check.txt) · `HornetFly_Rev65_Grouped.step` (historical export)

## Remaining blockers

- The 48 held connections still require actual load waveforms, fault energy, permissible voltage drop, copper temperature and a feasible battery corridor. DNP and protection topology retain their baseline configuration.
- The remaining 38 other connections need local escape, via or placement work. The native inventory lists the unresolved endpoints and disposition. The rejected I²C route crossed H5's chassis-only region. The outer-layer retry left an open.
- Remaining power widths and return paths require local re-layout, verified loading and the manufacturer's copper and via process. Existing width and clearance rules remain in force.
- The library discrepancies and remaining mechanical overlaps need controlled land-pattern and actual hardware comparisons. Dangling copper remains individually identified in the final report. Bulk stub removal was rejected when native checks did not confirm an improvement without regressions.

The board remains on engineering hold for manufacturing and powered testing.
