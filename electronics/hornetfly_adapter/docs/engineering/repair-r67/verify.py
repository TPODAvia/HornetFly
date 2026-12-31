"""Recheck the R67 inspection design with Python 3 and KiCad 10 CLI."""
from pathlib import Path
import csv
import hashlib
import json
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2]
DESIGN = PROJECT / "hardware-r67" / "HornetFly_Adapter"


def rows(filename):
    with open(filename, encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def require(condition, reason):
    if not condition:
        raise SystemExit(reason)


def run(*args):
    subprocess.run(["kicad-cli", *args], check=True)


def netlist(schematic, output):
    run("sch", "export", "netlist", "--format", "kicadxml", "-o", output, schematic)
    root = ET.parse(output)
    parts = {c.get("ref"): c for c in root.findall("components/comp")}
    pins = {(p.get("ref"), p.get("pin")): net.get("name")
            for net in root.findall("nets/net") for p in net}
    return parts, pins


def check(tmp):
    board = DESIGN.with_suffix(".kicad_pcb")
    sheet = DESIGN.with_suffix(".kicad_sch")
    run("sch", "erc", "--severity-all", "--exit-code-violations", "-o", tmp/"erc", sheet)
    for name, options in (("saved", []), ("refill", ["--refill-zones"])):
        run("pcb", "drc", *options, "--severity-all", "--all-track-errors",
            "--schematic-parity", "--exit-code-violations", "-o", tmp/name, board)
    settings = json.loads(DESIGN.with_suffix(".kicad_pro").read_text())
    drc = settings["board"]["design_settings"]
    require(not drc["drc_exclusions"], "Unexpected DRC exclusion")
    for rule in ("min_track_width", "min_clearance", "min_connection"):
        require(drc["rules"][rule] >= 0.20, f"Weakened {rule}")
    assignments = {(i["netclass"], i["pattern"]) for i in settings["net_settings"]["netclass_patterns"]}
    expected = {(r["Class"], n) for r in rows(HERE/"power-classes.csv")
                for n in r["Assigned nets"].split()}
    require(assignments == expected and len(expected) == 24, "Check net classes")
    parts, nets = netlist(sheet, tmp/"new.xml")
    _, old = netlist(PROJECT/"hardware"/sheet.name, tmp/"old.xml")
    delta = {p: (old.get(p, ""), nets.get(p, "")) for p in old.keys() | nets.keys()
             if old.get(p) != nets.get(p)}
    allowed = {(r["Reference"], r["Pin"]): (r["R66"], r["R67"])
               for r in rows(HERE/"pin-changes.csv")}
    require(delta == allowed and len(nets) == 712, "Review the pin changes against R66")
    for name, pins in {
        "CELL_MID": "J17.2 J28.1", "VBAT_RAW": "J28.2 Q11.5",
        "FC_SW_VBAT": "Q13.5 J29.2", "BEC_5V": "J1.1 C1.1 C2.1 TP1.1",
        "BQ_VC0": "TP12.1 U14.5 R47.2", "RADAR_WAKE": "U1.15 TP13.1",
        "RADAR_INT": "U1.28 TP14.1", "OP_5V": "F2.2 R45.1 U15.10",
        "OP_5V_SENSED": "R45.2 J4.2 J4.4 U15.9", "V_LTE": "U5.6 R46.1 U16.10",
        "V_LTE_SENSED": "R46.2 U7.19 U16.9",
    }.items():
        for pin in pins.split():
            require(nets.get(tuple(pin.split("."))) == name, f"Unexpected net at {pin}")
    hold = {k for k, item in parts.items() if item.find('property[@name="dnp"]') is not None}
    require({"C10", "C16", "R29", "R30", "Q11", "Q13", "U14", "U1", "U7"} <= hold,
            "Unqualified part enabled")
    features = {k for k in parts if k.startswith(("TP", "H"))} | {"J17", "J28", "J29", "J30"}
    fitted = parts.keys() - hold - features
    matrix = {r["Reference"]: r["Disposition"] for r in rows(HERE/"population.csv")}
    require((len(parts), len(hold), len(fitted)) == (202, 145, 32), "Unexpected population")
    for status, refs in (("DNP", hold), ("PCB feature", features), ("Inspection", fitted)):
        require({k for k, v in matrix.items() if v == status} == refs, f"Review {status}")
    bought = []
    for r in rows(HERE/"inspection-bom.csv"):
        refs = r["References"].split()
        require(len(refs) == int(r["Per board"]) and 5*len(refs) == int(r["Five boards"]),
                f"Bad count for {refs}")
        bought.extend(refs)
    require(sorted(bought) == sorted(fitted), "Inspection BOM mismatch")
    run("pcb", "export", "pos", "--exclude-dnp", "--format", "csv", "--units", "mm",
        "-o", tmp/"pos.csv", board)
    actual = [r for r in rows(tmp/"pos.csv") if r["Ref"] not in features]
    require(actual == rows(HERE/"inspection-positions.csv"), "Inspection positions changed")
    for side, suffix in (("top", "gtp"), ("bottom", "gbp")):
        stencil, = (HERE/"dfm-only").glob("*."+suffix)
        tags = set(re.findall(r"%TO.C,([^*]+)", stencil.read_text()))
        require(tags == {r["Ref"] for r in actual if r["Side"] == side}, f"Check {side} paste")
    for entry in (HERE/"snapshot.sha256").read_text().splitlines():
        digest, filename = entry.split("  ", 1)
        require(hashlib.sha256((PROJECT/filename).read_bytes()).hexdigest() == digest,
                f"Snapshot changed. Review and re-export {filename}")
    print("R67 inspection checks passed. Hardware qualification remains open.")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        check(Path(directory))
