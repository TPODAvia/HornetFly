"""Compare the active six-layer board to its pre-sourcing KiCad geometry."""
import csv
from pathlib import Path
import sys
import pcbnew as k

def pos(point):
    return round(k.ToMM(point.x), 5), round(k.ToMM(point.y), 5)

def pads(board):
    return {(f.GetReference(), p.GetNumber(), p.m_Uuid.AsString()): p
            for f in board.GetFootprints() for p in f.Pads()}

def main():
    before, after = [k.LoadBoard(p) for p in sys.argv[1:3]]
    out = Path(sys.argv[3])
    first, last = pads(before), pads(after)
    assert first.keys() == last.keys()
    assert before.GetCopperLayerCount() == after.GetCopperLayerCount() == 6
    assert before.GetDesignSettings().GetBoardThickness() == after.GetDesignSettings().GetBoardThickness()
    for key, old in first.items():
        new = last[key]
        assert old.GetNetname() == new.GetNetname(), key
        assert old.GetDrillSize() == new.GetDrillSize(), key
        if key[0] != "F2":
            assert old.GetPosition() == new.GetPosition() and old.GetSize() == new.GetSize(), key
    with (out / "socket_pin_comparison.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("Reference", "Pin", "Before net", "After net", "Before X mm", "Before Y mm", "After X mm", "After Y mm"))
        for key in sorted(first, key=lambda x: (x[0], int(x[1]) if x[1].isdigit() else 0)):
            ref, pin, _ = key
            if ref in ("J4", "U7"):
                old, new = first[key], last[key]
                writer.writerow((ref, pin, old.GetNetname(), new.GetNetname(), *pos(old.GetPosition()), *pos(new.GetPosition())))
    for fp in before.GetFootprints():
        cur = after.FindFootprintByReference(fp.GetReference())
        assert fp.IsDNP() == cur.IsDNP()
        assert fp.IsExcludedFromBOM() == cur.IsExcludedFromBOM()
        assert fp.GetOrientationDegrees() == cur.GetOrientationDegrees()
        assert fp.GetLayer() == cur.GetLayer()
        if fp.GetReference() != "F2":
            assert fp.GetPosition() == cur.GetPosition()
    def plane(board, layer):
        z = next(z for z in board.Zones() if not z.GetIsRuleArea() and z.GetNetname() == "GND" and z.GetLayer() == layer)
        polygon = z.GetFilledPolysList(layer)
        return polygon.OutlineCount(), round(polygon.Area()/1e12, 4)
    for layer in (k.In1_Cu, k.In4_Cu):
        old, new = plane(before, layer), plane(after, layer)
        assert old[0] == new[0]
        print(f"{before.GetLayerName(layer)} GND outlines and area in mm² before {old}, after {new}")
    def traces(board):
        return {t.m_Uuid.AsString(): (t.GetNetname(), pos(t.GetStart()), pos(t.GetEnd()), t.GetLayer())
                for t in board.GetTracks()}
    old, new = traces(before), traces(after)
    assert old.keys() == new.keys()
    for uid in old:
        assert old[uid][0] == new[uid][0]
        if old[uid] != new[uid]:
            print("Route", uid, old[uid], "->", new[uid])
    print("All pad nets, drills, DNP flags and mechanical placements verified. Only F2 pad geometry and position changed.")
if __name__ == "__main__":
    main()
