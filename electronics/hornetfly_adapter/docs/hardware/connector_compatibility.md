# Module socket compatibility

## Orange Pi J4

The [FH-00148 drawing](https://datasheet.lcsc.com/datasheet/pdf/cbc044e4b84c05c36000f76a2a61ac1b.pdf) specifies 40 contacts, 2.54 mm mating pitch and row spacing, 1.02 × 2.3 mm lands, a 7.8 mm overall land span and two Ø1.2 mm locating holes on 45.72 mm centers. The existing pattern uses 1.00 × 3.00 mm lands with 5.04 mm between SMT row centers and no locating holes. The trial uses 5.50 mm row centers and the two physical drills. Native DRC found 19 opens and drill conflicts at C21, R52 and a PERIPH3_EN via before possible rerouting.

The nominal insulator changes from 8.51 to 7.10 mm. A simple fully seated, equal-mating-pin assumption changes Orange Pi height by 1.41 mm toward the carrier. Actual change depends on pin projection, engagement and standoffs. The drawing gives a 3 A catalog rating and no simultaneous-load derating curve. The socket remains unsuitable for a drop-in change until the post clearances, header engagement, duct, plug insertion, ribbon paths, MicroSD access and hot-socket current are confirmed. Keep the retained [Samtec SMT socket](https://www.samtec.com/products/ssw-120-22-g-d-vs) in the active board.

## LTE U7

The [FH-00780 drawing](https://datasheet.lcsc.com/datasheet/pdf/04068f8443bb717abf7b90a00ea6675d.pdf) shows a 2.54 mm pitch, 8.50 ±0.15 mm housing, nominal 0.64 × 0.40 mm tails, 3.00 ±0.25 mm tail length and Ø1.02 mm recommended board holes. The nominal tail beyond a 1.6 mm board is 1.4 mm, excluding solder. The [Waveshare outline](https://www.waveshare.com/img/devkit/accBoard/SIM7600G-H-4G-Module/SIM7600G-H-4G-Module-details-size.jpg) places the 13-pin rows 35.56 mm apart on 2.54 mm pitch. The trial used physical centers along those rows and a 1.62 mm screening land diameter, with the existing longitudinal registration. Pad numbers were carried across from the original logical mapping.

The through-hole trial found 10 opens and numerous shorts and hole conflicts. New pads overlap bottom-side J6–J9, J11 and J13 copper. Across the inner layers the candidate also intersects LiDAR, SPI and standby routes. These connector coordinates are frozen. Candidate geometry therefore stays out of the active design. The SMT socket pair remains a separate purchase line at two per PCB, and U7 stays removable. Housing heights are nominally 8.50 versus 8.51 mm. Identical assembled height cannot be inferred. No height change was applied.

The [J4](../../validation/current/sourcing/connector_trials/J4.json) and [U7](../../validation/current/sourcing/connector_trials/U7.json) scratch reports include library-path issues because only the board and rule files went into the overlay directory. Their hole and copper findings are geometric trial results. The [active pin comparison](../../validation/current/sourcing/final/socket_pin_comparison.csv) shows all 40 J4 and 26 U7 physical pad coordinates and nets were preserved.

## JST SH housing

The [JST drawing](https://www.jst.com/wp-content/uploads/2025/06/eSH.pdf#page=2) lists SHR-06V-S and SHR-06V-S-B in the same SH connector family. [JST identifies the suffix difference](https://www.jst.com/resources/faq/) as the side protrusions on the -B variant. Quote the unsuffixed housing for J5, J22, J25, J26 and J27. Confirm cable retention and enclosure insertion before production. Existing board headers were preserved.
