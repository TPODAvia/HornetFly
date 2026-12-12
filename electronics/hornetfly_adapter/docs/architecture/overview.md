# System overview

![Subsystem overview](../assets/diagrams/system.svg)

HornetFly is a carrier for separate Linux computing, flight control, communications and peripheral modules. The companion module handles Linux-side integration; the flight controller is a separate embedded controller. The custom carrier groups power management, monitoring, connector interfaces and mechanical mounting. The two mechanical parts are independent of electrical CAD at regeneration time.

The hierarchy in the [native schematic](../../hardware/HornetFly_Adapter.kicad_sch) contains Host, Power, Standby, Fan Control, Flight Peripherals, Expansion, Peripherals, Radar Integration, Airspeed Branch, Power Monitoring, Input Protection and Chassis Mounting. Their editable files are in [sheets](../../hardware/sheets/). Historical Rev50 schematic previews are useful for orientation only; they predate later mounting changes.

See [power domains](power_domains.md), [hardware interfaces](../hardware/connectors.md) and [mechanical architecture](../mechanical/overview.md).
