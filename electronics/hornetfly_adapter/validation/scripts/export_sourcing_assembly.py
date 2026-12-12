"""Group a native HornetFly STEP export and screen the changed fuse placement."""
import csv
from pathlib import Path
import sys
import cadquery as cq

def load_native(path):
    original_add = cq.Assembly.add
    def add_unique(self, obj, *args, **kwargs):
        name = kwargs.get("name", getattr(obj, "name", "object"))
        candidate, count = name, 1
        while candidate in self.objects:
            count += 1
            candidate = f"{name}_{count}"
        return original_add(self, obj, *args, **dict(kwargs, name=candidate))

    cq.Assembly.add = add_unique
    try:
        return cq.Assembly.load(str(path))
    finally:
        cq.Assembly.add = original_add

def bucket(name):
    if name.startswith(("Orange_Pi_", "OPI_2x20")):
        return 1
    if name.startswith(("MicoAir", "REV47_MicoAir")):
        return 2
    if name.startswith(("Waveshare", "Rev25_LTE")):
        return 3
    if name.startswith(("Pi5_Active", "REV56_Blower", "REV47_Power_Solder")):
        return 4
    if name == "H5":
        return 5
    if name == "H6":
        return 6
    return 0

def screen(assembly, output):
    parts = [(p.name, p.toCompound(), p.loc.toTuple()[0]) for p in assembly.children]
    f2 = next((name, shape, loc) for name, shape, loc in parts
              if abs(loc[0]-200.715) + abs(loc[1]+106.5) < 0.001)
    a = f2[1]
    aa = a.BoundingBox()
    with output.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("Subject", "Nearby model", "Gap mm", "Intersection mm3"))
        for name, shape, _ in parts:
            if shape is a:
                continue
            bb = shape.BoundingBox()
            if any(getattr(aa, v+"min") > getattr(bb, v+"max")+2 or
                   getattr(bb, v+"min") > getattr(aa, v+"max")+2 for v in "xyz"):
                continue
            distance = a.distance(shape)
            volume = sum(s.Volume() for s in a.intersect(shape).Solids()) if distance < 1e-6 else 0
            writer.writerow(("F2", name, round(distance, 5), round(volume, 6)))

def main():
    source, output, clearances = map(Path, sys.argv[1:4])
    assembly = load_native(source)
    labels = ("Adapter PCB and soldered components", "Orange Pi assembly", "MicoAir assembly",
              "LTE assembly", "Blower", "Flight controller holder", "Orange Pi ventilation duct")
    groups = [cq.Assembly(name=label) for label in labels]
    for part in assembly.children:
        groups[bucket(part.name)].add(part)
    assert all(group.children for group in groups)
    result = cq.Assembly(name="HornetFly sourcing revision")
    for group in groups:
        result.add(group)
    result.export(str(output))
    screen(assembly, clearances)
    readback = load_native(output)
    assert len(readback.children) == len(labels), len(readback.children)
    print(f"Verified {len(readback.children)} top-level groups")

if __name__ == "__main__":
    main()
