# Power-stage engineering hold

The native open inventory identifies each held endpoint on VBAT_RAW, CELL_MID, PACK_FET_SRC, FC_SW_VBAT, VBAT_PROTECTED, VBAT_SERVO_PROTECTED, VBAT_FUSED, PACK_GATE, PACK_EN, PACK_G_Q11, PACK_G_Q13 and PACK_VCAP. Copper, population, protection topology and the midpoint planning corridor are protected from the ordinary routing trials.

| Domain | Input and decision required |
| --- | --- |
| Battery and midpoint | Battery and cell specifications, loaded voltage, measured propulsion current waveform, RMS and peak duration, reverse energy, permissible drop and fault interruption. Determine whether the interrupted inner corridor can meet the verified copper requirement or requires a separate propulsion interconnect. |
| Q11/Q13 and U18 | Verify assignment at the actual package, common-source reference, default inhibition, inrush and retry, clamp, safe operating area, hot current sharing and cooling limits. Review gate control under brownout and loss of host supply. |
| U23/U24 and F1 | Confirm actual fitted eFuse and fuse orderable components, current-limit and timer values from the actual load waveform, reverse behavior and thermal envelope. Confirm upstream fault isolation and required coordination. |
| Copper and manufacturing | Obtain finished copper tolerance, plated barrel specification, guaranteed etch and mask capability, assembly reflow limits and minimum creepage/clearances applicable to the selected process. Establish continuous and transient temperature and drop budgets before rating a path. |
| Qualification | Verify current distribution and fault response on approved fixtures after independent review. The board remains on manufacturing and powered-testing hold. |

[Native endpoint inventory](final/unconnected.csv) · [Earlier electrical review](../rev64/electrical_review.md)
