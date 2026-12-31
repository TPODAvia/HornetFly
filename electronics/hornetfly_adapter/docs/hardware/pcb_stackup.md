# R67 six-layer board

The [native PCB](../../hardware-r67/HornetFly_Adapter.kicad_pcb) and [engineering fabrication constraints](../engineering/repair-r67/dfm-only/README.md) supersede the earlier four-layer description. No supplier build is approved.

| Layer | Copper | Main use | Dielectric below |
|---|---:|---|---:|
| F.Cu | 70 µm | Components, propulsion and local distribution | 0.20 mm prepreg |
| In1.Cu | 35 µm | Ground with limited signal crossings | 0.30 mm core |
| In2.Cu | 35 µm | Power including CELL_MID, plus routes | 0.30 mm prepreg |
| In3.Cu | 35 µm | Second midpoint path, power and signals | 0.30 mm core |
| In4.Cu | 35 µm | Ground and local battery distribution | 0.20 mm prepreg |
| B.Cu | 70 µm | Components, power and signals | — |

The nominal 1.6 mm target needs a supplier stack. The specified 1.30 mm dielectrics and 0.28 mm copper sum to 1.58 mm before the two modeled 0.01 mm mask layers. Confirm finished thickness convention, Dk, copper roughness, plating and the actual USB differential geometry. Retain the 0.20 mm minimum track, clearance and connection width. Confirm filled, planarized, copper-capped vias before any release.
