#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
board=hardware/HornetFly_Adapter.kicad_pcb
rev=${1:-64}
out=docs/assets/rev"$rev"
mkdir -p "$out"
for layer in F.Cu B.Cu In1.Cu In2.Cu; do
    mirror=()
    if [[ $layer == B.Cu ]]; then mirror=(--mirror); fi
    kicad-cli pcb export svg "${mirror[@]}" --mode-single --fit-page-to-board --exclude-drawing-sheet -l "$layer,Edge.Cuts" -o "$out/$layer.svg" "$board"
done
kicad-cli pcb export svg --mode-single --fit-page-to-board --exclude-drawing-sheet -l F.Cu,In1.Cu,In2.Cu,B.Cu,Edge.Cuts -o "$out/all-copper.svg" "$board"
kicad-cli pcb render --side top --rotate 24,0,18 --width 1800 --height 1050 --background opaque -o "$out/assembly.png" "$board"
kicad-cli pcb export step --force -o "${2:-mechanical/assembly/HornetFly_Rev${rev}_Full_Assembly.step}" "$board"
