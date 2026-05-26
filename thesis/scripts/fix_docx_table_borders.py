"""Add visible grid borders to all tables in a Pandoc-generated .docx (stdlib only)."""
from __future__ import annotations

import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W_NS}

BORDER_SIDES = ("top", "left", "bottom", "right", "insideH", "insideV")


def _tag(name: str) -> str:
    return f"{{{W_NS}}}{name}"


def _ensure_tbl_borders(tbl: ET.Element) -> None:
    tbl_pr = tbl.find("w:tblPr", NS)
    if tbl_pr is None:
        tbl_pr = ET.Element(_tag("tblPr"))
        tbl.insert(0, tbl_pr)

    borders = tbl_pr.find("w:tblBorders", NS)
    if borders is None:
        borders = ET.SubElement(tbl_pr, _tag("tblBorders"))

    for side in BORDER_SIDES:
        el = borders.find(f"w:{side}", NS)
        if el is None:
            el = ET.SubElement(borders, _tag(side))
        el.set(_tag("val"), "single")
        el.set(_tag("sz"), "4")
        el.set(_tag("space"), "0")
        el.set(_tag("color"), "auto")


def fix_docx(path: Path) -> None:
    if not path.is_file():
        raise FileNotFoundError(path)

    with zipfile.ZipFile(path, "r") as zin:
        names = zin.namelist()
        doc_xml = zin.read("word/document.xml")

    root = ET.fromstring(doc_xml)
    tables = root.findall(".//w:tbl", NS)
    for tbl in tables:
        _ensure_tbl_borders(tbl)

    new_xml = ET.tostring(root, encoding="utf-8", xml_declaration=True)

    tmp = path.with_suffix(".docx.tmp")
    with zipfile.ZipFile(path, "r") as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/document.xml":
                data = new_xml
            zout.writestr(item, data)

    tmp.replace(path)
    print(f"Table borders applied: {path} ({len(tables)} table(s))")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python fix_docx_table_borders.py <file.docx> [...]", file=sys.stderr)
        sys.exit(1)
    for arg in sys.argv[1:]:
        fix_docx(Path(arg).resolve())


if __name__ == "__main__":
    main()
