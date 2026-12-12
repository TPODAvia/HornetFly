# Rev64 PCB stackup

| Layer | Nominal copper | Intended use |
| --- | ---: | --- |
| F.Cu | 70 µm | Top component escapes and local distribution |
| In1.Cu | 35 µm | Common ground reference |
| In2.Cu | 35 µm | Distribution and secondary routes |
| B.Cu | 70 µm | Bottom component escapes and signals |

The native prototype specifies 0.20 / 0.97 / 0.20 mm dielectrics and 1.6 mm nominal finished thickness. Its geometry is a starting point for the fabricator. Obtain the actual copper and dielectric build, material Dk at frequency, solder mask, finished hole tolerances, drill plating, minimum annular ring and etched clearances before predicting impedance or current capacity.

Rev64 sets the global trace and copper-clearance minima to 0.20 mm. It retains the existing power class constraints, 0.50 mm copper-to-edge spacing, and 0.25 mm hole constraints. No manufacturing exceptions have been pre-approved for the provisional footprints.
