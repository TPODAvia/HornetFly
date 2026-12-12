# Mounting architecture

![Dimensioned carrier mounting pattern](../assets/diagrams/mounting.svg)

All seven H1–H7 holes are nominal Ø3.2 mm plated through holes with Ø5 mm copper lands, 0.9 mm radial annulus and Ø6 mm hardware reserve. H1–H4 are case-only; H5/H6 are shared, H7 supports the exhaust tail. The FC holder retains separate module mounting bores and two non-fastened nose rests. Each plated ring is electrically isolated on the PCB. R77 remains DNP with both terminals isolated. Conductive hardware may still join rings through the enclosure.

| Ref | KiCad X,Y (mm) | Purpose |
| --- | --- | --- |
| H1 | 103, 83 | Case |
| H2 | 103, 125 | Case |
| H3 | 210, 83 | Case |
| H4 | 210, 125 | Case |
| H5 | 142, 90.5 | Shared cooling |
| H6 | 142, 117.5 | Shared cooling |
| H7 | 210, 111 | Tail exhaust |

[Coordinate CSV](mounting_coordinates.csv). CAD uses X = KiCad X, Y = −KiCad Y, Z = 0 at carrier top. H7 has a nominal 1.4 mm edge ligament and the hardware reserve reaches the board edge. Verify screw head, washers, access and pressure hose clearance. These are nominal dimensions, not a released fastener specification.
