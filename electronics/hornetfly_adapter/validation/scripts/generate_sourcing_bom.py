"""Generate sourcing CSVs from the current KiCad schematic and an archived catalog snapshot."""
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
import csv
import json
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
BOM = ROOT / "bom"
SOURCE = BOM / "sourcing"
POLICY = json.loads((SOURCE / "rfq_policy.json").read_text())
SELECT = json.loads((SOURCE / "design_selections.json").read_text())
DATE = POLICY["snapshot_date"]
STOCK = json.loads((SOURCE / f"lcsc_snapshot_{DATE}.json").read_text())
COUNT = POLICY["board_quantity"]

def read_csv(path):
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))

def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def lcsc(code):
    return f"https://www.lcsc.com/product-detail/{code}.html" if code else ""

def native_components():
    schematic = ROOT / "hardware/HornetFly_Adapter.kicad_sch"
    with tempfile.TemporaryDirectory() as tmp:
        xml = Path(tmp) / "design.xml"
        subprocess.run(["kicad-cli", "sch", "export", "netlist", "--format", "kicadxml",
                        "-o", str(xml), str(schematic)], check=True, stdout=subprocess.DEVNULL)
        return {node.attrib["ref"]: node for node in ET.parse(xml).findall("./components/comp")}

def native_fields(comp):
    return {f.attrib["name"]: f.text or "" for f in comp.findall("./fields/field")}

def update_inventory(components):
    rows = read_csv(BOM / "Adapter_BOM.csv")
    for row in rows:
        ref = row["Reference"]
        if ref not in SELECT:
            continue
        selected = SELECT[ref]
        comp = components[ref]
        fields = native_fields(comp)
        row["Native schematic value"] = comp.findtext("value")
        if "value" in selected:
            row["Value"] = row["Native schematic value"]
        row["KiCad footprint"] = comp.findtext("footprint")
        assert int(row["Qty fitted"]) == int(comp.find("./property[@name='dnp']") is None), ref
        for to, key in (("Manufacturer", "Manufacturer"), ("MPN", "MPN"),
                        ("Supplier or source URL", "LCSC_URL")):
            if key in fields:
                row[to] = fields[key]
        if "alternate" in selected:
            row["Verified alternate"] = "Exact MPN supplier: " + selected["alternate"]
        if ref == "F2":
            row["STEP path"] = "${KIPRJMOD}/3d/Littelfuse_451_2410.step"
        if ref in {"C10", "C16", "C23", "C24"}:
            row["Tolerance"] = "±5%" if ref in {"C10", "C16"} else "±10%"
            row["Electrical rating"] = "22 pF, C0G, 50 V" if ref in {"C10", "C16"} else "1 µF, X7R, 10 V"
        if ref in {"F1", "F2"}:
            row["Electrical rating"] = "Catalog 125 V AC/DC, protection qualification pending"
        row["Sourcing status"] = fields["Sourcing_Status"]
    # Preserve the descriptive fields on the original inventory rows.
    for row in rows:
        row.setdefault("Sourcing status", "")
    write_csv(BOM / "Adapter_BOM.csv", rows)
    return {r["Reference"]: r for r in rows}

def offer(code, quantity, mpn):
    data = STOCK.get(code, {})
    if not code:
        return "See alternate supplier", "", "", "", "", ""
    if not data or data["mpn"].casefold() != mpn.casefold():
        return "Catalog identity not verified", "", "", "", "", ""
    stock = data.get("stockNumber")
    minimum = data.get("minBuyNumber", 1)
    multiple = data.get("split", 1) or 1
    order_count = ((max(quantity, minimum) + multiple - 1) // multiple) * multiple
    if stock is None or stock < order_count:
        return "Insufficient for rounded lot" if stock is not None else "Stock unavailable", stock, minimum, multiple, order_count, ""
    prices = [p for threshold, p in data.get("price", []) if threshold <= order_count]
    return "Snapshot stock covers rounded lot", stock, minimum, multiple, order_count, prices[-1] if prices else ""

def procurement(components, inventory):
    groups = {}
    seen = set()
    for r in read_csv(SOURCE / "purchasing_baseline.csv"):
        key = r["Reference"]
        refs = [t.strip() for t in key.split(",")]
        code = r["LCSC Part #"]
        mpn = r["Orderable MPN"]
        mf = r["Candidate manufacturer"]
        alternative = POLICY["alternate_sources"].get(code, "")
        status = "Quote only; validate exact parts and assembly"
        mechanical = "Existing board lands; verify exact part drawing before fit"
        electrical = "Existing electrical design; review listed rating and application qualification"
        override = POLICY["external_housing_codes"].get(key)
        if override:
            code, mf, mpn = override, STOCK[override]["brandNameEn"], STOCK[override]["mpn"]
            mechanical = "JST SH family mating drawing; no side protrusions on unsuffixed housing"
        elif key == "U7 socket pair":
            code, mf, mpn = "", "Samtec", "SSW-113-22-G-S-VS"
            alternative = "https://www.samtec.com/products/ssw-113-22-g-s-vs"
            mechanical = "Retained SMT carrier geometry; mating and reflow fit pending"
        elif key in ("R25", "R27"):
            code, mf, mpn = "", "", ""
            status = "Unresolved exact active value; ask supplier to quote " + components[key].findtext("value")
            electrical = POLICY["sample_notes"][key]
        elif key == "D6":
            status = "Littelfuse RFQ sample only; actual BOM retains ST device. Approve clamp and fault pulse before interchange."
        elif all(ref in SELECT and "code" in SELECT[ref] for ref in refs):
            data = [native_fields(components[ref]) for ref in refs]
            assert len({f["LCSC"] for f in data}) == 1
            code, mf, mpn = [data[0][field] for field in ("LCSC", "Manufacturer", "MPN")]
            alternative = POLICY["alternate_sources"].get(code, "")
            status = data[0]["Sourcing_Status"]
            if key == "F2":
                mechanical = "Native lands match Littelfuse 451 reference pattern"
        if all(ref in inventory for ref in refs):
            assert not seen.intersection(refs), refs
            seen.update(refs)
            fitted = [ref for ref in refs if inventory[ref]["Qty fitted"] == "1"]
            values = [components[ref].findtext("value") if ref in components else inventory[ref]["Value"] for ref in refs]
            footprint = ", ".join(sorted({inventory[ref]["KiCad footprint"] for ref in refs}))
        else:
            assert key == "U7 socket pair" or key.startswith("Mating housings for "), key
            fitted, values, footprint = [], [r["Value"]], r["Package / footprint"]
            if key.startswith("Mating housings for"):
                if not override:
                    mechanical = "JST SH family mating candidate; confirm retention and enclosure fit"
                electrical = "External housing; verify wire and crimp constraints"
        ident = (code, mf, mpn) if mpn else ("unresolved", key)
        g = groups.setdefault(ident, dict(refs=[], values=set(), footprints=set(), fitted=[], per=0,
                                         mf=mf, mpn=mpn, code=code, alternative=alternative,
                                         states=set(), mech=set(), elec=set()))
        g["refs"].append(key)
        g["fitted"].extend(fitted)
        g["values"].update(values)
        g["footprints"].add(footprint)
        g["states"].add(status)
        g["mech"].add(mechanical)
        g["elec"].add(electrical)
        g["per"] += int(r["Qty per PCB"])
    assert set(inventory)-seen == set(POLICY["pcb_exclusions"])-{"H7"}
    result = []
    for g in groups.values():
        qty = g["per"] * COUNT
        state, stock, moq, multiple, order, price = offer(g["code"], qty, g["mpn"])
        result.append({
            "Reference": "; ".join(g["refs"]), "Value": "; ".join(sorted(g["values"])),
            "Manufacturer": g["mf"], "Orderable MPN": g["mpn"], "Package / footprint": "; ".join(sorted(g["footprints"])),
            "LCSC Part #": g["code"], "Product URL": lcsc(g["code"]), "Alternative supplier": g["alternative"],
            "Qty per PCB": g["per"], "Qty for five": qty, "LCSC stock status": state, "LCSC stock": stock,
            "MOQ": moq, "Order multiple": multiple, "Rounded quote quantity": order, "USD unit price snapshot": price,
            "USD extended available subtotal": str(Decimal(str(price))*order) if price != "" else "",
            "Verification date": DATE, "Approved alternative": "No alternate installation approved",
            "Mechanical compatibility": "; ".join(sorted(g["mech"])),
            "Electrical compatibility": "; ".join(sorted(g["elec"])),
            "Assembly status": ("Fitted refs: "+", ".join(g["fitted"])) if g["fitted"] else "DNP or external; loose parts only",
            "Purchasing status": "; ".join(sorted(g["states"]))
        })
    return result

def main():
    components = native_components()
    inventory = update_inventory(components)
    purchase = procurement(components, inventory)
    write_csv(BOM / "LCSC_Purchasing_BOM.csv", purchase)
    choices = []
    for ref, code in POLICY["optional_samples"].items():
        part = STOCK[code]
        qty = 10 if ref == "U7 socket pair" else 5
        state, stock, moq, multiple, rounded, price = offer(code, qty, part["mpn"])
        choices.append({"Reference": ref, "Manufacturer": part["brandNameEn"], "MPN": part["mpn"], "LCSC": code,
                        "Product URL": lcsc(code), "Requested sample quantity": qty, "Stock status": state,
                        "Stock": stock, "MOQ": moq, "Order multiple": multiple, "Rounded quote quantity": rounded,
                        "USD unit price": price, "Verification date": DATE, "Disposition": POLICY["sample_notes"][ref]})
    write_csv(BOM / "Component_Alternatives.csv", choices)
    crimp = read_csv(SOURCE / "crimp_baseline.csv")
    crimp[0]["Quote status"] = "Separate line only. Excluded from the main quantity and price."
    write_csv(BOM / "JST_Crimp_Contacts_Separate.csv", crimp)
    priced = [Decimal(r["USD extended available subtotal"]) for r in purchase if r["USD extended available subtotal"]]
    print(f"{len(purchase)} grouped lines, {sum(r['Qty for five'] for r in purchase)} pieces before MOQ rounding")
    print(f"{len(priced)} priced LCSC lines, partial subtotal USD {sum(priced):.2f}")

if __name__ == "__main__":
    main()
