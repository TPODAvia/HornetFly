# 140 A propulsion interconnect design basis

The Carrier Rev66 accessory routes are available in KiCad. An additional VBAT_PROTECTED connection was completed using the existing copper-width rules while retaining the existing fuse and eFuse. The full propulsion path remains open.

The full-current interconnect interfaces are pack negative, the series midpoint between the two cells, pack positive at the protected switching-stage input, and the switched output and return to the ESC assembly. The external switching stage has to preserve reverse-polarity and load-disconnect behavior. Any carrier measurement taps and accessory feeds need a separately rated and protected interface. A direct jumper from pack positive to the ESC would bypass the switch. [TI LM74502](https://www.ti.com/product/LM74502)

The electrical sizing calls for a dedicated harness or busbar. As an example, a 100 mV drop budget at 140 A allows 0.714 mΩ across whatever section receives that budget. That includes the section's conductor, contacts and terminations. The Q11/Q13 back-to-back switch also needs its own drop and thermal budget. Using both devices' 0.49 mΩ maximum ON resistance from the 50 A, 10 V datasheet test as an illustration gives 0.137 V and 19.2 W for the pair at 140 A. That extrapolation is not an operating-point guarantee. [Infineon IQD005N04NM6SC datasheet](https://www.infineon.com/assets/row/public/documents/24/49/infineon-iqd005n04nm6sc-datasheet-en.pdf)

Physical closure requires the exact cell and fault-current limits, the available size and length for the harness and switch, and an independently verifiable current rating for the selected ESC terminations and all interconnects. The present PCB's solder lands, MOSFET thermal path and clearances do not establish a 140 A rating. The schematic protection topology and population were preserved.

[Native rail inventory](../../validation/current/power_rebuild/rails.csv) · [Native DRC](../../validation/current/power_rebuild/drc.txt)
