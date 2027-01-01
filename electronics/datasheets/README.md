# HornetFly component reference library

[Search by MPN, reference or supplier code](index.csv) • [PDFs](components/) • [Mechanical purchasing workbook](../../mechanical/bom/HornetFly-NX.xlsx)

The index maps all 64 rows in the [adapter purchasing CSV](../hornetfly_adapter/manufacturing/BOM/Purchasing_BOM.csv), additional socket and contact options, sensor devices and system modules to local files. The 75 entries share 41 PDFs. Each entry records its source, page count and SHA-256. Identical supplier documents share a single file, sometimes named for the first MPN. Use the index for the other variants. Family sheets cover multiple package and value codes. Check exact suffix, footprint and electrical limits before purchasing. Listing a document does not approve population or substitution.

## Avionics

| Equipment | Local document | Scope |
|---|---|---|
| MicoAir743v2 AIO 35A | [Manual](modules/MicoAir743.txt) | Confirm FC variant |
| MicoVIO | [Manual](modules/MicoVIO.txt) | Visual odometry |
| MG-A01 and M10G-5883 | [GPS manual](modules/MicoGPS.txt) | Resolve receiver choice in NX |
| MicoAir TRS | [System manual](modules/TRS.txt) | Rev05 candidate. The NX RL24F mini identity remains unresolved |
| IMX462 | [Camera wiki](modules/IMX462.txt) | Check 127° variant |
| SIM7600 family | [Module wiki](modules/SIM7600E.txt), [schematic](components/SIM7600X-schematic.pdf), [AT commands](components/SIM7600-series-AT.pdf) | Verify the actual Waveshare revision and jumper settings |
| Orange Pi Zero 3W | [User manual](components/OrangePi.pdf) | A733 |
| VIFLY Finder 2 | [Wiring](components/VIFLY.pdf) | Buzzer |
| EVE 30PL | [Cell specification](components/EVE-30PL.pdf) | Check applicable cell revision. The source bears a confidentiality notice. Review distribution rights before publishing. |
| XM125, MS4525DO and TMF8829 | [Radar](components/XM125.pdf), [pressure](components/MS4525DO.pdf), [ToF](components/TMF8829.pdf) | Device or module data only. Confirm carrier pinout and supply independently. |
| Blower | [Pi 5 Active Cooler brief](components/PiCooler.pdf) | Comparison only. Exact installed blower remains unidentified. |

The six text snapshots include original URLs. Use the online originals for diagrams and formatting. The PDFs include manufacturer documents served through LCSC and distributor mirrors. This is a local reference collection dated 1 January 2027. Verify redistribution rights before sharing.

## Motor and servo

No standalone manufacturer PDF was verified for either item. [DJI Mini 3 Pro motor specifications](https://www.dji.com/mini-3-pro/specs) identify the 1504C at 2824 rpm/V and 7.4 V. [EMAX ES9052MD](https://shop.emaxmodel.com/products/es9052-coreless-motor-all-purpose-use-digital-servo) is the owner-selected 5.5 g servo. See the [local load assessment](../hornetfly_adapter/docs/engineering/repair-r67/README.md) for the assumptions and outstanding measurements. Do not infer wiring or stall ratings from CAD alone.
