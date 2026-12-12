# HornetFly DRC Repair fabrication and assembly RFQ

**Quote and DFM review only.** Exported from the saved HornetFly DRC Repair PCB with KiCad 9.0.8. The saved design has three courtyard errors at H6 and H7, zero DRC warnings, zero opens, zero schematic parity findings and zero ERC findings. The high-current path remains unqualified for 120 A. Hold fabrication, population and powered testing pending engineering release.

## Fabrication specification

- Nominal outline 113 × 48 mm with routed blower opening. Use the Gerber outline, including internal cuts. The KiCad job bounding box includes the 0.05 mm plotting line.
- FR-4, six copper layers, 1.6 mm nominal total thickness, and ENIG. Quote green mask and white silkscreen.
- Finished copper, top to bottom, 70 / 35 / 35 / 35 / 35 / 70 µm. The Gerber layers from top to bottom are F_Cu, In1_Cu, In2_Cu, In3_Cu, In4_Cu, B_Cu.
- Nominal interlayer dielectric thicknesses are 0.20 / 0.30 / 0.30 / 0.30 / 0.20 mm. Please provide actual dielectric, finished copper and via-barrel plating for review. Request a separate quote line for impedance service if specified after stackup review.
- Excellon drill files are metric and use the absolute Gerber origin. The drill report shows 614 plated and zero unplated drill hits. The NPTH file is empty by design. The seven mounting bores are plated. The outline routes the cutouts.

## Assembly scope

The RFQ BOM includes soldered board-side connectors, the Orange Pi socket, passives, shunts, discretes, and the radar LDO. Two BOM/CPL variants price 37 placements without XM125 or 38 with the soldered XM125. Quote both sides. Mounting hardware, wires, harnesses, external sensors and the plug-in Orange Pi, LTE module and flight controller are outside scope. If desired, price the two U7 board-side LTE socket strips as separate line items once their exact MPNs are confirmed. The U7 removable module is excluded from the positions. DNP and other exclusions are listed separately. Paste Gerbers are the native board output. Generate the production stencil from the approved fitted list after review.

The quote follows the current fitted configuration. Numerous regulator and protection parts are DNP. The cost does not represent a complete operational aircraft controller.

## Budget estimate for five units in USD

| Item | Five total | Per unit |
|---|---:|---:|
| Bare PCB | $60–150 | $12–30 |
| Two-sided assembly, setup, stencil and feeder allowance | $85–150 | $17–30 |
| Fitted parts excluding XM125 | $125–225 | $25–45 |
| Assembled adapter without XM125 | $270–525 | $54–105 |
| Assembled adapter with XM125 | $370–645 | $74–129 |

The bare PCB range is a planning allowance above a published standard 100 × 100 mm six-layer baseline. The 113 mm dimension, copper build and exact stackup can change pricing. Assembly includes allowance above published standard double-sided setup and stencil fees. Parts assume 21 JST headers, one candidate Samtec socket and the other currently fitted components. Allow an extra $20–24 per unit for XM125 itself. No cart quote or complete supplier stock check was performed. Excludes freight, tax, import charges and qualification. Ask the fabricator for a firm quote and DFM feedback before releasing the order.

Pricing references include [JLCPCB multilayer pricing examples](https://jlcpcb.com/resources/multi-layer-pcb), [JLCPCB six-layer copper and finish capabilities](https://jlcpcb.com/6-layer-pcb/), [JLCPCB assembly fee schedule](https://jlcpcb.com/help/article/pcb-assembly-price), [DigiKey Samtec socket](https://www.digikey.com/en/products/detail/samtec-inc/SSW-120-22-G-D-VS/7893787) and [Mouser XM125 pricing](https://www.mouser.com/en/c/sensors/motion-position-sensors/?m=Acconeer).
