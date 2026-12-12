# Rev64 signal integrity review

The native connector map preserves USB DP/DM between the existing service and FC connectors. Connectivity, copper lengths and layer use are reported separately from impedance. A 90 Ω USB target is provisional until the fabricator's stack and the intended harness are available. Review differential coupling, via symmetry, residual skew and gaps in the return plane on the selected route. USB cable and connector qualification remains open.

The Orange Pi is the shared SPI bus master. Confirm actual clock edge rates, branch loads, deselected MISO behavior and probe ringing before selecting termination. Verify I²S clock/data return continuity. The FC airspeed I²C and the Orange Pi I²C0 are separate. Measure installed pull-ups and bus capacitance and check power-off injection before approving either bus. Check address straps, UART direction and Linux pin multiplexing on the exact hardware image. The carrier pinout describes physical connections.

[Layer views](../../docs/assets/rev64) · [Routing summary](../../validation/current/rev64/routing_summary.json)
