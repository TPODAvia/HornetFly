# Rev64 routing strategy

Native ERC, DRC and parity checks establish the baseline. The first routing pass addressed ground, chassis, the USB service connection, the airspeed rail and the open expansion UART. The next pass addressed local supplies and telemetry. A third pass routed selected SPI, audio, UART, I²C and support nets. Specctra sessions were imported into KiCad and fills recomputed for connectivity checks. The router excludes L2 from new routes and excludes unqualified battery and propulsion rails. KiCad is authoritative for constraints the router does not enforce, including power widths and hardware rules.

The midpoint planning area reserves x146–151 mm on In2.Cu from y86–122 mm in routing trials. This area intersects retained secondary copper and does not establish a usable 5 mm conductor. L2 carries common GND. All mounting rings and both R77 pads are isolated on the PCB. R77 remains DNP. Converter, servo, host and modem zones retain their separate nets across shunts and switches.

See the native reports for unresolved copper and the electrical review for load evidence needed before completing the protection and propulsion corridors.
