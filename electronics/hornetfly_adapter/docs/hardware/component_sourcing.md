# Component sourcing

Catalog snapshot captured 2026-12-12 from LCSC product-page data. Individual quantities, minimums, multiples and price tiers are preserved in [the snapshot](../../bom/sourcing/lcsc_snapshot_2026-12-12.json). The [purchasing BOM](../../bom/LCSC_Purchasing_BOM.csv) was generated from the native schematic, the verified BOM inventory and the [purchasing policy](../../bom/sourcing/rfq_policy.json). It audits the supplied 83-line baseline and groups identical SKUs. A catalog balance is a snapshot and needs confirmation at order time.

| Reference | Part and supplier | Stock snapshot | Disposition |
|---|---|---:|---|
| J4 | Samtec SSW-120-22-G-D-VS · [C5761919](https://www.lcsc.com/product-detail/C5761919.html) · [DigiKey](https://www.digikey.com/en/products/detail/samtec-inc/SSW-120-22-G-D-VS/7893787) | 6 LCSC | Retained SMT |
| J4 alternate | Liansheng FH-00148 · [C2685092](https://www.lcsc.com/product-detail/C2685092.html) | 2,484 | Sample only |
| U7 sockets | Samtec [SSW-113-22-G-S-VS](https://www.samtec.com/products/ssw-113-22-g-s-vs) | Ask Samtec to confirm | 10 SMT strips for five boards |
| U7 alternate | Liansheng FH-00780 · [C2685211](https://www.lcsc.com/product-detail/C2685211.html) | 3,590 | Sample only |
| C10, C16 | Samsung CL10C220JB8NNNC · [C1653](https://www.lcsc.com/product-detail/C1653.html) | 522,050 | Updated native selection |
| C23, C24 | Samsung CL10B105KP8NNNC · [C95843](https://www.lcsc.com/product-detail/C95843.html) | 254,250 | Updated native selection |
| R25 | Yageo RC0603FR-071M33L · [C482628](https://www.lcsc.com/product-detail/C482628.html) | 3,700 | Sample only. Native value 1.32 MΩ |
| R27 | Yageo RC0603FR-071M13L · [C482614](https://www.lcsc.com/product-detail/C482614.html) | 2,700 | Sample only. Native value 1.12 MΩ |
| F1 | Littelfuse 045106.3MRL · [C178982](https://www.lcsc.com/product-detail/C178982.html) | 6,055 | Candidate, DNP |
| F2 | Littelfuse 0451004.MRL · [C27515](https://www.lcsc.com/product-detail/C27515.html) | 8,725 | Candidate, DNP |
| Six-pin housings | JST SHR-06V-S · [C265411](https://www.lcsc.com/product-detail/C265411.html) | 88,180 | External hardware |
| Q11, Q13 | Infineon IQD005N04NM6SCATMA1 · [C42231658](https://www.lcsc.com/product-detail/C42231658.html) · [DigiKey](https://www.digikey.com/en/products/detail/infineon-technologies/IQD005N04NM6SCATMA1/25595571) | 10 LCSC | Retained exact part, DNP |
| R55, R56 | Yageo RC1206FR-7W270RL · [C859158](https://www.lcsc.com/product-detail/C859158.html) | 7,150 | 270 Ω ±1%, 0.5 W candidate. Verify pulse and fault limit |
| R65, R66 | Yageo RC1206FR-07820RL · [C137231](https://www.lcsc.com/product-detail/C137231.html) | 5,700 | 820 Ω ±1%, 0.25 W candidate. Verify drive current |
| D6 | Littelfuse SMBJ16CA · [C151255](https://www.lcsc.com/product-detail/C151255.html) | 8,085 | Quote sample. Native inventory retains ST. Verify clamp and pulse energy |
| R69, R74 | Viking ARG03FTC6983 · [C218123](https://www.lcsc.com/product-detail/C218123.html) | 3,000 | 698 kΩ ±1% 0603 candidate. Verify divider thresholds |

Two other exact SKUs have zero LCSC balance. The Murata 47 µF GRM32ER71A476ME15L has a [Newark listing](https://www.newark.com/murata/grm32er71a476me15l/cap-47-f-10v-20-x7r-1210/dp/08AC2728). The Panasonic AQY221R2VY has a [Mouser listing](https://www.mouser.com/en/ProductDetail/Panasonic-Industry/AQY221R2VY). Treat both as quote options and reconfirm available quantities. The legacy lower-height SMT strip SSM-113-S-SV-P-TR was out of stock in the snapshot and remains outside the main quote. R25 and R27 still lack verified procurement options at their exact retained values.

The five-board requirement remains **985 pieces across 66 grouped lines**, plus 565 crimp contacts separately. The 61 priced LCSC lines total **USD 431.84 before tax and freight**, using 2,510 pieces after those lines’ minimum orders and multiples. The remaining five quote lines, fabrication, the stencils, and optional samples are excluded. This partial subtotal is not a supplier quote.
