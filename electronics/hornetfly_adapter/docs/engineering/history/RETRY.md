# HornetFly six-layer routing retry

**Incomplete engineering prototype. Keep unpowered. Do not fabricate.** Open [the native project](../../../hardware/HornetFly_Adapter.kicad_pro). The [prior trial](SIX_LAYER.md) and its reports are historical.

## Results

KiCad 9.0.8 checked the refilled native board with schematic parity and all track errors enabled. [DRC](../../../validation/current/retry/drc.txt) shows 27 remaining connections on eight nets, six courtyard errors and 58 footprint library mismatch warnings. [ERC](../../../validation/current/retry/erc.txt) and schematic parity have zero findings. No new opens or increased violation counts appear in the [comparison](../../../validation/current/retry/compare.txt). There are no reported copper clearance, width or short errors. The board still fails DRC.

All eleven gaps outside the input-stage hold were closed. [Endpoint changes](../../../validation/current/retry/connector_status.csv) and [track counts and lengths](../../../validation/current/retry/paths.csv) accompany the [six copper plots](../../../validation/current/retry/layers/). See [original and changed objects](../../../validation/current/retry/changes.txt) for exact placements and trace edits.

* Rotated R36 and offset Q6 to escape both peripheral-enable branches and SLEEP_ACTIVE. Rerouted adjacent UART, audio, tachometer, radar and SPI connections to reach UART1 TX.
* Reworked J25 fanout and nearby PWM, LiDAR and LTE service traces for RTS and CTS. Moved the CTS via and reshaped I²C and monitor traces to connect R48 to U21. Verify analog noise pickup at the converter.
* Moved C44 to clear U24 timing capacitor C45. Shifted a servo protected supply via while retaining the other via and 1.30 mm link. Check the U24 bypass loop when VBAT_RAW is completed and check via proximity to U4 for solder wicking.
* Reconstructed the U20 polarity LED and cell-status escapes around PACK_VALID. Jogged audio and FC RX near U19 and I²C and GPIO near U20. CELL_OK_CHAIN uses 112.666 mm of trace to avoid crossing the converter and severing ground. Check noise immunity and logic margin. A shorter trial fragmented the reference plane further.
* The original gap beside U23 was 0.55 mm against 0.60 mm for a 0.20 mm escape with 0.20 mm clearance on each side. Moved U23, C42, R67 and R71 locally for the ILM connection. Shifted the protected output pour and the nearby fused supply, BEC and ground vias. C42.2 uses direct GND fill to avoid a starved thermal. Check assembly heat and rework access. The seven moved parts remain DNP. All other footprint positions, all pad nets, sides and population flags were preserved.

## Open engineering decisions

[Native remaining endpoints](../../../validation/current/retry/unconnected.csv) include 12 VBAT_RAW, four CELL_MID, two PACK_FET_SRC, three PACK_EN, three PACK_GATE and one each on PACK_G_Q11, PACK_G_Q13 and PACK_VCAP. These are the previously held input power and control circuits. They include sense branches. The 27 gaps do not all carry propulsion current. Preserve the hold pending the switching stage decision, current and fault envelope, transient and inrush review, gate and source reference layout, thermal limits, protection, copper and via process data and interconnect qualification. The six-layer stack does not establish 140 A capability.

The design rules now permit CELL_OK_CHAIN, LTE_RTS, LTE_CTS, LIDAR_CS4 and OP_GPIO29_UART1_TX on In1.Cu. Width and clearance limits remain unchanged. [Ground fill measurements](../../../validation/current/retry/reference_plane.txt) show In1 ground went from one outline at 3874.49 mm² to three at 3787.80 mm². [Each region contains ground vias](../../../validation/current/retry/in1_regions.txt). In4 remains a dedicated single ground fill at 4239.36 mm². Review current returns, especially at signal layer changes. No ground opens were reported. USB impedance and bus timing remain unverified.

Expanded the In2 protected supply locally near U20 to maintain its 2.60 mm fill setting and continuity around escape vias. Check current spreading at that constriction and at the shifted BEC via. The protected In2 fill now measures 392.49 mm². [Sampled midpoint copper](../../../validation/current/retry/filled_sections.txt) decreased from 10.00 to 9.43 mm at y = 106 mm and 5.52 to 5.37 mm at y = 120 mm. These samples sum copper along cuts and cannot certify a continuous minimum cross-section or permissible temperature rise.

## Mechanical review

The `SixRetry.step` (historical export) includes reference geometry. [CadQuery screening](../../../validation/current/retry/clearance.csv) compared moved models against components within a 1 mm expanded bounding box. No positive solid intersection was detected in those pairs. R71 has only 0.005 mm nominal gap to the blower reference. This is inadequate evidence of physical clearance. Verify actual tolerances before any population decision. The unchanged H6 courtyard conflicts involve D5, R56, U2, F1 and D7. H7 conflicts with U11. Verify screw and washer envelopes and review the 58 library mismatches before release. No physical fit, load, thermal or powered tests were performed.
