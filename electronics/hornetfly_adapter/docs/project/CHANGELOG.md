# Changelog

## Rev67 — Unreleased

- Keep the R67 inspection project in [hardware-r67](../../hardware-r67/) alongside the R66 production baseline. See the [repair record](../engineering/repair-r67/README.md) for native checks and outstanding qualification work.
- Repair mounting, power distribution, sensing and USB routing. Add three copper test points. Keep seven additional parts unpopulated. No new purchased components.
- Keep propulsion on board and unqualified. The generated plots and inspection population are for engineering review only.

## Rev66 — Production file baseline

The annotated tag `hornetfly-adapter-r66` marks commit `75b2c89`. Its `manufacturing.zip` contains the R66 Gerbers and a BOM with 67 main lines (985 pieces), including ten U7 socket strips, plus a separate optional line for 565 crimp contacts. The standalone CSV at that commit contains 64 lines (975 pieces) and omits the sockets and contacts. Use the original archive when tracing the submitted files. The tag records file history and confers no electrical or flight qualification.

## Rev66 — Systematic routing reconstruction and DRC resolution

- Reduced reported width findings to 186 and open connections to 83. Reconstructed the LiDAR power net and repaired SPI and UART branches.
- Relocated R77 and rerouted the local switched supply to clear its H5 courtyard conflict. Retained all population restrictions and the power-stage hold.
- Added UUID-level width reconciliation, annotated congestion views and native before-and-after reports.

## Rev65 — DRC cleanup and layout optimization

- Cleared C4's H6 courtyard conflict with a local placement adjustment.
- Corrected 33 silkscreen text findings, widened local copper within unchanged DRC constraints and reduced native opens from 89 to 86.
- Preserved the power-stage hold, all connector positions and all component population flags. Captured before-and-after native reports and refreshed the grouped STEP assembly.

## Rev64 — PCB Routing & Layout Optimization

- Refilled and updated four-layer routing in staged passes. Preserved the native outline, module placement and connector assignments.
- Corrected schematic symbol compatibility and board parity. Added native baseline and current engineering validation.
- Preserved the unqualified propulsion and manufacturing hold. Added routing and power review, current PCB views and grouped STEP.

## Rev63 — documentation and repository presentation
- Consolidated GitHub README and topic-based documentation; added nominal CAD demonstration renders and schematic diagrams.
- Moved unchanged native KiCad project and libraries into `hardware/`; exposed current mechanical source and exports.
- Preserved historical files under `archive/`; added repository checks and explicit qualification status.
- No PCB circuitry, footprints, geometry, DNP flags or CAD source changes.

## Rev62 — plated H7 and cable access
- H7 PTH chassis mount; 12 motor lead and two power lead apertures.

## Rev61 — three-point mounting
- Reserved H1–H4 for case, shared H5/H6, added H7 tail support.

## Rev60–57 — mechanical cooling prototypes
- Independent parameterized models, compact port openings and contoured dual housings.

## Rev56–53 — mechanical detailing
- M3 mounts, rounded blower, silkscreen review, R3 carrier outline and refined companion model.

## Earlier revisions
- Preserve the archive for detailed engineering history. Historical routing and power-stage reports do not establish current qualification.
