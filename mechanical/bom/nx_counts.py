"""NX Open Python journal. Count nested occurrences in the displayed assembly."""
from collections import Counter
import csv
from datetime import datetime
import os


def count(root):
    totals = Counter()
    def visit(parent):
        for item in parent.GetChildren():
            if item.IsSuppressed:
                continue
            part = item.Prototype
            if not part or not part.IsFullyLoaded:
                raise RuntimeError("Fully load the assembly before counting " + item.DisplayName)
            totals[part.FullPath] += 1
            visit(item)
    visit(root)
    return totals


def main():
    import NXOpen
    session = NXOpen.Session.GetSession()
    top = session.Parts.Display
    if not top or os.path.basename(top.FullPath).lower() != 'hornetfly_assembly.prt':
        raise RuntimeError("Display HornetFly_assembly.prt first")
    counts = count(top.ComponentAssembly.RootComponent)
    target = os.path.join(os.path.expanduser('~'), datetime.now().strftime('HornetFly-NX-%Y%m%d-%H%M%S.csv'))
    with open(target, 'x', newline='', encoding='utf-8-sig') as file:
        writer = csv.writer(file)
        writer.writerow(['NX reference', 'Unsuppressed occurrences', 'Prototype path'])
        for path, qty in sorted(counts.items()):
            writer.writerow([os.path.splitext(os.path.basename(path))[0], qty, path])
    session.ListingWindow.Open()
    session.ListingWindow.WriteLine(target)


if __name__ == '__main__':
    main()
