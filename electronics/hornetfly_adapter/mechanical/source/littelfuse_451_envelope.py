"""Generate the nominal Littelfuse 451 series ceramic and end-cap envelope."""
from pathlib import Path
import sys
import cadquery as cq

def generate(output: Path) -> None:
    length, width, height, cap = 6.10, 2.69, 2.69, 1.45
    def box(span, center_x):
        return cq.Workplane("XY").box(span, width, height).translate((center_x, 0, height / 2))
    assembly = cq.Assembly(name="Littelfuse 451 nominal envelope")
    assembly.add(box(length - 2 * cap, 0), name="Ceramic body", color=cq.Color(0.90, 0.88, 0.80))
    for sign, name in ((-1, "Left termination"), (1, "Right termination")):
        assembly.add(box(cap, sign * (length - cap) / 2), name=name, color=cq.Color(0.72, 0.68, 0.51))
    assembly.export(str(output))

if __name__ == "__main__":
    generate(Path(sys.argv[1]))
