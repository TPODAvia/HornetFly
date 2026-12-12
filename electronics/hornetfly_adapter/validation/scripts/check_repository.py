"""Check current Markdown and native project-local STEP paths; archive is excluded."""
from pathlib import Path
import re, sys
root=Path(__file__).resolve().parents[2]
problems=[]
for p in root.rglob('*.md'):
    if 'archive' in p.relative_to(root).parts or '3d' in p.relative_to(root).parts: continue
    for target in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
        target=target.split('#',1)[0]
        if not target or '://' in target or target.startswith('mailto:'):continue
        if not (p.parent/target).exists():problems.append(f'{p.relative_to(root)}: {target}')
board=root/'hardware/HornetFly_Adapter.kicad_pcb'
for path in set(re.findall(r'\(model "\$\{KIPRJMOD\}/([^"\n]+)"',board.read_text())):
    if not (board.parent/path).is_file():problems.append('Missing model: '+path)
for table in ['fp-lib-table','sym-lib-table']:
    for path in re.findall(r'\(uri "\$\{KIPRJMOD\}/([^"\n]+)"',(board.parent/table).read_text()):
        if not (board.parent/path).exists():problems.append('Missing library: '+path)
for path in re.findall(r'\(property "Sheetfile" "([^"]+)"', (board.parent/'HornetFly_Adapter.kicad_sch').read_text()):
    if not (board.parent/path).is_file():problems.append('Missing schematic sheet: '+path)
print('\n'.join(problems) if problems else 'Current documentation links and project-local references: PASS')
sys.exit(bool(problems))
