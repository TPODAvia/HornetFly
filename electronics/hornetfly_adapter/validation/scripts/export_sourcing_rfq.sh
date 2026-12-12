#!/usr/bin/env bash
# Export quotation data for the retained SMT socket geometry.
set -euo pipefail
root=$(cd "$(dirname "$0")/../.." && pwd)
cd "$root"
p=hardware/HornetFly_Adapter.kicad_pcb
out=manufacturing/sourcing_rfq
mkdir -p "$out"/{Gerbers,NC_Drill,Stencils,BOM}
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT

kicad-cli pcb export gerbers --subtract-soldermask \
  --layers F.Cu,In1.Cu,In2.Cu,In3.Cu,In4.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,F.Paste,B.Paste,Edge.Cuts \
  -o "$out/Gerbers/" "$p"
kicad-cli pcb export drill --format excellon --drill-origin absolute \
  --excellon-separate-th --generate-report --report-path "$out/NC_Drill/Drill_Report.txt" \
  -o "$out/NC_Drill/" "$p"
kicad-cli pcb export pos --format csv --units mm --side both \
  -o "$out/Component_Positions.csv" "$p"

/usr/bin/python3 - "$p" "$tmp/HornetFly_Adapter.kicad_pcb" <<'PY'
import os
import sys
import pcbnew as k

board = k.LoadBoard(sys.argv[1])
removed = 0
for footprint in board.GetFootprints():
    for pad in footprint.Pads():
        if footprint.GetReference() not in ("U1", "U11") and pad.GetAttribute() == k.PAD_ATTRIB_SMD:
            continue
        layers = pad.GetLayerSet()
        was_paste = layers.Contains(k.F_Paste) or layers.Contains(k.B_Paste)
        layers.RemoveLayer(k.F_Paste)
        layers.RemoveLayer(k.B_Paste)
        pad.SetLayerSet(layers)
        removed += int(was_paste)
assert removed == 28, removed
k.SaveBoard(sys.argv[2], board)
print(f"Removed {removed} radar paste apertures from stencil copy. The THT sensor already had none.", flush=True)
os._exit(0)
PY
# Preserve the original plot settings in the temporary stencil-only copy.
cp hardware/HornetFly_Adapter.kicad_pro "$tmp/"
kicad-cli pcb export gerbers --layers F.Paste,B.Paste -o "$tmp/" "$tmp/HornetFly_Adapter.kicad_pcb"
cp "$tmp/HornetFly_Adapter-F_Paste.gtp" "$out/Stencils/Front_Paste.gbr"
cp "$tmp/HornetFly_Adapter-B_Paste.gbp" "$out/Stencils/Rear_Paste.gbr"

for name in LCSC_Purchasing_BOM Component_Alternatives JST_Crimp_Contacts_Separate external_mating_hardware; do
    cp "bom/$name.csv" "$out/BOM/"
done
