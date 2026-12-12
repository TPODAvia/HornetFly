# Carrier PCB

| Item | Nominal value |
| --- | --- |
| Outline | 113 × 48 mm |
| Thickness | 1.6 mm |
| Outer radius | R3 |
| Layers | F.Cu / In1.Cu / In2.Cu / B.Cu |
| Mounting holes | H1–H7, M3 PTH Ø3.2 mm |
| PCB footprint count | 202 (text audit) |

![Component-side carrier](../assets/renders/hornetfly_carrier_top.png)
![Reverse-side carrier](../assets/renders/hornetfly_carrier_bottom.png)

Rev64 preserves the geometry and updates native copper. Current layer exports are in the [Rev64 routing views](../assets/rev64). The [native DRC](../../validation/current/rev64/drc.txt) identifies the remaining connections and rule failures.

[EDA project](../../hardware/README.md) · [Mount coordinates](../mechanical/mounting.md) · [Validation](../testing/validation.md).

## Rev64 layer views

- [F.Cu · red](../assets/rev64/F.Cu.svg)
- [In1.Cu · green](../assets/rev64/In1.Cu.svg)
- [In2.Cu · orange](../assets/rev64/In2.Cu.svg)
- [B.Cu · blue, viewed from the rear](../assets/rev64/B.Cu.svg)
- [All copper layers](../assets/rev64/all-copper.svg)


## Rev65 layout review

[Front copper](../assets/rev65/F.Cu.svg) · [L2 ground](../assets/rev65/In1.Cu.svg) · [L3 distribution](../assets/rev65/In2.Cu.svg) · [Rear copper](../assets/rev65/B.Cu.svg) · [All copper](../assets/rev65/all-copper.svg)

[Native validation and layout changes](../../validation/current/rev65/README.md)


## Rev66 routing views

[Front copper](../assets/rev66/F.Cu.svg) · [L2 ground](../assets/rev66/In1.Cu.svg) · [L3 distribution](../assets/rev66/In2.Cu.svg) · [Rear copper](../assets/rev66/B.Cu.svg) · [All copper](../assets/rev66/all-copper.svg)

[Regional congestion before](../assets/rev66/regions-before.svg) · [Regional congestion after](../assets/rev66/regions-after.svg) · [Validation and remaining decisions](../../validation/current/rev66/README.md)
