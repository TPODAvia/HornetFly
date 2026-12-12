#!/usr/bin/env bash
set -uo pipefail
root=$(cd "$(dirname "$0")/../.." && pwd)
out=$(realpath -m "${1:-$root/validation/native-output}")
mkdir -p "$out"
cd "$root/hardware"
status=0
kicad-cli version || exit 1
kicad-cli sch erc --severity-all --exit-code-violations -o "$out/erc.txt" HornetFly_Adapter.kicad_sch || status=1
kicad-cli pcb drc --schematic-parity --all-track-errors --severity-all --exit-code-violations -o "$out/drc.txt" HornetFly_Adapter.kicad_pcb || status=1
exit "$status"
