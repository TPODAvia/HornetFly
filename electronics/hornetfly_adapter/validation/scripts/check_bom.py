from pathlib import Path
import re, csv, sys
r=Path(__file__).resolve().parents[2]
s=(r/'hardware/HornetFly_Adapter.kicad_pcb').read_text()
refs=set(re.findall(r'\(property "Reference" "([^"]+)"',s))
with (r/'bom/Adapter_BOM.csv').open(newline='',encoding='utf-8-sig') as f: rows=list(csv.DictReader(f))
bom={x['Reference'] for x in rows}
# H7 was explicitly added as exclude_from_bom, not a purchased component.
missing=refs-bom-{'H7'};extra=bom-refs
print(f'PCB references: {len(refs)}; BOM references: {len(bom)}; H7 excluded; missing: {sorted(missing)}; extra: {sorted(extra)}')
print('Reference-set comparison only; quantities, DNP, MPN and schematic parity are not qualified.')
sys.exit(bool(missing or extra or len(rows)!=len(bom)))
