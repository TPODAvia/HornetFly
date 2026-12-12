# Validation entry points

- `current/`: Rev62 geometry reports and Rev63 documentation/source audit.
- `legacy_evidence/`: earlier checks supporting historical context, not a current pass.
- `scripts/check_repository.py`: checks local documentation links and project STEP references.
- `scripts/check_bom.py`: reference-set comparison only. H7 is excluded by design.
- `scripts/run_native_checks.sh`: native KiCad ERC and DRC entry point (KiCad 9 required).

GitHub workflows check documentation and independent CAD generation; a manual native EDA workflow uses KiCad 9 tooling if available. Workflows are newly authored and have not been executed on GitHub. All actual native violations must remain visible. Review [current status](../docs/testing/validation.md).

[Rev64 current results](current/rev64) contain native baseline and final checks, geometry deltas and engineering release blockers.

[Rev65 current validation](current/rev65/README.md) includes native diagnostics, before-and-after DRC attribution, all remaining connections and the placement delta.

[Rev66 current validation](current/rev66/README.md) includes native diagnostics and regional routing deltas.
