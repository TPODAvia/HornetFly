# Power-only layout checkpoint

Engineering hold. No fabrication, energization or flight release. This file supersedes earlier routing summaries for this copy. The current native reports and before/after inventories are in [power_rebuild](../../../validation/current/power_rebuild/). Open hardware/HornetFly_Adapter.kicad_pro.

KiCad 9.0.8 after refilling and saving twice found 209 opens, down from 215. All prior closed nets remain continuous. Of 26 selected groups, all 26 are connected, including the three newly completed battery branches. Track length in rails.csv excludes pours. Six courtyard errors remain near H6 and H7, with 58 footprint library warnings. No other DRC violations apart from opens. ERC and parity returned zero findings.

## Changes

- Rebuilt the servo input path to both U4 inputs and local capacitors. Moved the crossing servo output branch onto In2. Added paired transitions for the protected and fused paths and a 1.30 mm front fused trunk. New In2 battery distribution pours use 2.60 mm minimum fill thickness. The local F.Cu output fanouts on U23/U24 use 0.30 mm minimum polygon thickness at the 0.30 mm terminal, opening into paired vias. These short pad interfaces require fabrication and current review. No track-rule changes. [TI pin functions and layout guidance](https://www.ti.com/lit/ds/symlink/tps25947.pdf)
- Rerouted PERIPH_5V and the isolated chassis trace around the new copper. R77 remains DNP. Connected the local BEC pour with two via pairs. One via at 190.55,105.073 joins the pour via a 1.50 mm In2 track. Vias and fill membership are recorded in placement_and_vias.txt.
- Connected U16.7, U1.2, U9.2, J8.2, U2.2 and U15.2 directly to adjacent ground fill where only one thermal spoke previously formed. Verify reflow heat balance. Ground continuity alone cannot establish pack return capacity.
- Only R68 moved, from (135,111.25) to (135.85,109.95) mm and from 0 to 90 degrees to clear the fuse exit. DNP states unchanged. The placement STEP including DNP was exported before final ground fill edits, with unchanged component positions. Local solid intersections at R68 returned zero in the nominal model. Physical tolerances and cable fit remain unverified.

## Remaining opens

The [rail inventory](../../../validation/current/power_rebuild/rails.csv) lists every held endpoint. CELL_MID 5, VBAT_RAW 15, PACK_FET_SRC 3 and FC_SW_VBAT 1 are unresolved. PACK_EN 3, PACK_GATE 3, PACK_G_Q11 1, PACK_G_Q13 1 and PACK_VCAP 1 remain on the same hold. Another 176 signal and support opens include regulator feedback, enable and monitoring circuits. No protector bypass or component population change was made.

See [midpoint calculation](../PROPULSION_WIDTH.md) and [switch and interconnect review](../PROPULSION_INTERCONNECT.md). The 140 A case exceeds the proposed midpoint voltage-drop budget in the reserved corridor even before contact and return losses. A rated separate interconnect and independently reviewed switch or a documented lower current envelope are needed. Confirm cell limits, fault interruption, load duration, thermal boundaries, finished copper and via plating. No current capability or thermal qualification is implied.
