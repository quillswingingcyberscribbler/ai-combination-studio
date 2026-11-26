#!/usr/bin/env python3
"""Remove a saved local-folder path from an XLSX package, preserving its content.

This changes only the absPath-only AlternateContent element in xl/workbook.xml.
It never removes sensitivity labels, author attribution, connections or formulas.
It does not save or recalculate a workbook through a spreadsheet engine.
"""

import argparse
import copy
import io
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
import zipfile


ABS_PATH_NS = "http://schemas.microsoft.com/office/spreadsheetml/2010/11/ac"
MC_NS = "http://schemas.openxmlformats.org/markup-compatibility/2006"
PATH_WRAPPER = re.compile(
    rb'<(?P<mc>[A-Za-z_][\w.-]*):AlternateContent\b[^>]*>\s*'
    rb'<(?P=mc):Choice\b[^>]*>\s*'
    rb'<(?P<xp>[A-Za-z_][\w.-]*):absPath\b[^>]*/>\s*'
    rb'</(?P=mc):Choice>\s*</(?P=mc):AlternateContent>'
)


def sanitized_xml(xml):
    # iterparse yields (event, (prefix, URI)); normalize without serializing XML.
    namespaces = dict(item for _, item in ET.iterparse(io.BytesIO(xml), events=("start-ns",)))
    root = ET.fromstring(xml)
    paths = list(root.iter(f"{{{ABS_PATH_NS}}}absPath"))
    if not paths:
        return xml, 0
    removed = 0

    def replace(match):
        nonlocal removed
        if (namespaces.get(match.group("mc").decode()) == MC_NS
                and namespaces.get(match.group("xp").decode()) == ABS_PATH_NS):
            removed += 1
            return b""
        return match.group(0)

    result = PATH_WRAPPER.sub(replace, xml)
    if removed != len(paths) or list(ET.fromstring(result).iter(f"{{{ABS_PATH_NS}}}absPath")):
        raise ValueError("Unrecognized absPath structure; no file was written. Inspect the metadata manually.")
    return result, removed


def sanitize(source, output):
    with zipfile.ZipFile(source) as original:
        xml, count = sanitized_xml(original.read("xl/workbook.xml"))
        payload = io.BytesIO()
        with zipfile.ZipFile(payload, "w") as result:
            result.comment = original.comment
            for info in original.infolist():
                data = xml if info.filename == "xl/workbook.xml" else original.read(info.filename)
                result.writestr(copy.copy(info), data)
        with zipfile.ZipFile(payload) as result:
            if result.namelist() != original.namelist():
                raise ValueError("Package entry list changed unexpectedly.")
            for name in original.namelist():
                expected = xml if name == "xl/workbook.xml" else original.read(name)
                if result.read(name) != expected:
                    raise ValueError(f"Unexpected package change: {name}")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(payload.getvalue() if count else source.read_bytes())
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path, help="A separate output file; the source remains untouched.")
    args = parser.parse_args()
    if args.source.resolve() == args.output.resolve():
        parser.error("Use a separate output path, then replace the intended release copy after review.")
    try:
        count = sanitize(args.source, args.output)
    except (OSError, ValueError, zipfile.BadZipFile, ET.ParseError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(f"Removed {count} saved local-folder metadata element(s). All other package content is unchanged.")
    print("Sensitivity-label metadata, if present, was preserved. This is not a publication-permission check.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
