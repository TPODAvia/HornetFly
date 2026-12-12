# Accessory power routing candidate

Based on the Rev66 battery and protection candidate with the full-width VBAT_FUSED trial retained. Signal routing is deferred. This pass closed six native connections in total. The Orange Pi feed and LTE sensed rail now show zero native opens. R20 and C10 moved by 0.55 and 0.48 mm respectively to clear the BEC_5V output escape. The nominal assembly solids show no increased intersection. Native ERC and schematic parity pass, and the final DRC reports zero width, clearance and short violations. The production hold remains.

Two accessory gaps remain, one on BEC_5V at the C20 branch and one on OP_5V_SENSED between the R45 load-side circuit and U15. The last trial closed the latter electrically and isolated U15's ground pad, so it was reverted. Forty opens remain on the held power-stage and gate-control nets. The 140 A screening decision requires a separately qualified propulsion interconnect that preserves the required switching and protection functions. This copy does not implement that architecture change.

[Rail endpoints and widths](../../../validation/current/power_rebuild/rails.csv) · [Native DRC](../../../validation/current/power_rebuild/drc.txt) · [Placement clearance check](../../../validation/current/power_rebuild/feedback_clearance.txt) · [Propulsion width decision](../PROPULSION_WIDTH.md)

## Follow-up escape routing

The Orange Pi sensed supply now has native continuity. The route reaches INA226 U15 through pin 9 and the existing short to pin 8. The U15 ground via was relocated and the local 3.3 V branch was rebuilt at 0.25 mm, preserving both GND and OP_3V3 connectivity. No footprint positions changed in this pass. Native ERC and schematic parity pass, with no width, short or clearance findings.

The C20 BEC_5V branch is the only remaining accessory power gap. Full-width outer and inner route variants, a local pour and C20 relocation trials did not yield an accepted route. Forty earlier held propulsion and gate-control opens remain. The main propulsion path still requires the separate rated interconnect from the 140 A sizing decision. KiCad was not reopened.

## C20 completion

The C20 BEC_5V feed is connected with 0.75 mm outer-layer and 1.50 mm internal-layer traces. A new ground stitching via reconnects the bottom return copper around the reroute. A duplicate drill was removed and the zones were refilled. Final KiCad checks confirm zero native opens on the 23 selected accessory and ground nets, zero track-width, clearance or short findings, and zero ERC and schematic parity findings.

The separately rated propulsion path remains outstanding. The 40 held battery, power-stage and gate-control opens were preserved. No signal routing or fabrication release was performed.
