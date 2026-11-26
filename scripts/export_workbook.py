#!/usr/bin/env python3
"""Export the workbook's reference records without changing or evaluating Excel.

Python 3.10+; standard library only. Run from any working directory.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import posixpath
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timedelta
from itertools import combinations_with_replacement
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_WORKBOOK = ROOT / "workbook" / "AI_Combination_Studio.xlsx"
NS = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
REL_ID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
TABLES = {
    "Models": "models",
    "SupportRoles": "support_roles",
    "Patterns": "patterns",
    "References": "references",
    "LegacyJudgments": "legacy_judgments",
    "LegacyReferences": "legacy_references",
}
ERRORS = {"#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!", "#SPILL!", "#CALC!"}


@dataclass
class Cell:
    value: Any
    formula: str | None = None
    formula_attributes: dict[str, str] | None = None
    data_type: str = "n"
    has_cache: bool = False


def column_number(label: str) -> int:
    result = 0
    for character in label:
        if not "A" <= character <= "Z":
            raise ValueError(f"Invalid column: {label!r}")
        result = result * 26 + ord(character) - ord("A") + 1
    return result


def column_label(number: int) -> str:
    if number < 1:
        raise ValueError("Column numbers start at 1")
    label = ""
    while number:
        number, remainder = divmod(number - 1, 26)
        label = chr(65 + remainder) + label
    return label


def split_ref(reference: str) -> tuple[int, int]:
    match = re.fullmatch(r"\$?([A-Z]+)\$?([1-9][0-9]*)", reference)
    if not match:
        raise ValueError(f"Invalid cell reference: {reference!r}")
    return column_number(match[1]), int(match[2])


def field_name(header: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", header.lower()).strip("_")


def text_runs(element: ET.Element | None) -> str:
    if element is None:
        return ""
    # Explicit paths exclude phonetic annotation runs from displayed text.
    nodes = list(element.findall("s:t", NS))
    nodes.extend(element.findall("s:r/s:t", NS))
    return "".join(node.text or "" for node in nodes)


def parse_cell(element: ET.Element, shared_strings: list[str]) -> Cell:
    kind = element.get("t", "n")
    value_node = element.find("s:v", NS)
    formula_node = element.find("s:f", NS)
    raw = value_node.text if value_node is not None else None
    if kind == "inlineStr":
        value = text_runs(element.find("s:is", NS))
    elif kind == "s":
        if raw is None:
            raise ValueError(f"Shared-string cell {element.get('r')} has no index")
        value = shared_strings[int(raw)]
    elif kind == "b":
        if raw not in ("0", "1", None):
            raise ValueError(f"Invalid boolean at {element.get('r')}")
        value = None if raw is None else raw == "1"
    elif kind in ("str", "e", "d"):
        value = raw if raw is not None else ("" if kind == "str" else None)
    elif raw is None:
        value = None
    else:
        try:
            numeric = float(raw)
            value = int(numeric) if numeric.is_integer() else numeric
        except ValueError as error:
            raise ValueError(f"Invalid numeric cell {element.get('r')}: {raw!r}") from error
    return Cell(
        value=value,
        # An empty shared formula is still a formula, and is not evaluated here.
        formula=None if formula_node is None else (formula_node.text or ""),
        formula_attributes=None if formula_node is None else dict(formula_node.attrib),
        data_type=kind,
        has_cache=value_node is not None,
    )


def resolve_part(source_part: str, target: str) -> str:
    resolved = posixpath.normpath(
        target.lstrip("/") if target.startswith("/") else posixpath.join(posixpath.dirname(source_part), target)
    )
    if resolved.startswith("../") or resolved == "..":
        raise ValueError(f"Relationship escapes the package: {target!r}")
    return resolved


def relationships(archive: zipfile.ZipFile, part: str) -> dict[str, str]:
    folder, name = posixpath.split(part)
    rel_part = posixpath.join(folder, "_rels", name + ".rels")
    if rel_part not in archive.namelist():
        return {}
    return {
        element.attrib["Id"]: resolve_part(part, element.attrib["Target"])
        for element in ET.fromstring(archive.read(rel_part))
        if element.get("TargetMode") != "External"
    }


class Workbook:
    """Read values, formulas, native table definitions and source locations."""

    def __init__(self, path: Path):
        self.path = path
        self.sheets: dict[str, dict[str, Cell]] = {}
        self.sheet_states: dict[str, str] = {}
        self.tables: dict[str, dict[str, Any]] = {}
        self.package_names: list[str] = []
        self.date_1904 = False
        with zipfile.ZipFile(path) as archive:
            corrupt_part = archive.testzip()
            if corrupt_part:
                raise ValueError(f"Corrupt XLSX member: {corrupt_part}")
            self.package_names = archive.namelist()
            strings = []
            if "xl/sharedStrings.xml" in self.package_names:
                strings = [text_runs(item) for item in ET.fromstring(archive.read("xl/sharedStrings.xml"))]
            workbook = ET.fromstring(archive.read("xl/workbook.xml"))
            self.has_absolute_path_metadata = any(element.tag.rsplit("}", 1)[-1] == "absPath" for element in workbook.iter())
            properties = workbook.find("s:workbookPr", NS)
            self.date_1904 = properties is not None and properties.get("date1904", "0") in ("1", "true")
            workbook_rels = relationships(archive, "xl/workbook.xml")
            for sheet in workbook.findall("s:sheets/s:sheet", NS):
                name = sheet.attrib["name"]
                part = workbook_rels[sheet.attrib[REL_ID]]
                root = ET.fromstring(archive.read(part))
                cells = {
                    cell.attrib["r"]: parse_cell(cell, strings)
                    for cell in root.findall("s:sheetData/s:row/s:c", NS)
                }
                self.sheets[name] = cells
                self.sheet_states[name] = sheet.get("state", "visible")
                sheet_rels = relationships(archive, part)
                for table_part in root.findall("s:tableParts/s:tablePart", NS):
                    table = ET.fromstring(archive.read(sheet_rels[table_part.attrib[REL_ID]]))
                    table_name = table.attrib["name"]
                    if table_name in self.tables:
                        raise ValueError(f"Duplicate native table: {table_name}")
                    self.tables[table_name] = {
                        "name": table_name,
                        "sheet": name,
                        "range": table.attrib["ref"],
                        "headers": [column.attrib["name"] for column in table.findall("s:tableColumns/s:tableColumn", NS)],
                        "totals_rows": int(table.get("totalsRowCount", "0")),
                    }

    def value(self, sheet: str, reference: str) -> Any:
        cell = self.sheets[sheet].get(reference)
        return None if cell is None else cell.value

    def rows(self, table_name: str) -> tuple[list[dict[str, Any]], dict[str, Any]]:
        table = self.tables[table_name]
        first, last = table["range"].split(":")
        first_col, first_row = split_ref(first)
        last_col, last_row = split_ref(last)
        if last_col - first_col + 1 != len(table["headers"]):
            raise ValueError(f"Header count does not match {table_name}'s range")
        fields = [field_name(header) for header in table["headers"]]
        if len(set(fields)) != len(fields):
            raise ValueError(f"Column names collide after normalization in {table_name}")
        columns = {
            field: {"header": header, "column": column_label(first_col + offset)}
            for offset, (field, header) in enumerate(zip(fields, table["headers"]))
        }
        rows = []
        for number in range(first_row + 1, last_row - table["totals_rows"] + 1):
            row = {field: self.value(table["sheet"], info["column"] + str(number)) for field, info in columns.items()}
            if not any(value is not None and value != "" for value in row.values()):
                continue
            row.update(source_sheet=table["sheet"], source_table=table_name, source_row=number)
            rows.append(row)
        return rows, {"source_sheet": table["sheet"], "source_table": table_name, "source_range": table["range"], "columns": columns}


def reference_ids(value: str | None) -> list[str]:
    return re.findall(r"\bR\d{3}\b", value or "")


def excel_datetime(serial: int | float, date_1904: bool = False) -> str:
    # Excel's fictitious 1900-02-29 cannot be represented by Python datetime.
    if not date_1904 and 60 <= serial < 61:
        raise ValueError("Excel serial 60 is the fictitious 1900-02-29")
    epoch = datetime(1904, 1, 1) if date_1904 else datetime(1899, 12, 30)
    adjusted = serial + 1 if not date_1904 and serial < 60 else serial
    return (epoch + timedelta(days=adjusted)).isoformat(timespec="seconds")


def stack_records(book: Workbook) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    sheet = "Stack Studio"
    # Card headings are ordinary values. Navigation links contain the same text,
    # but are formulas and are therefore excluded.
    starts = []
    for reference, cell in book.sheets[sheet].items():
        if re.fullmatch(r"B\d+", reference) and isinstance(cell.value, str) and cell.formula is None:
            match = re.fullmatch(r"(ST\d+)\s+(.+)", cell.value)
            if match:
                starts.append((int(reference[1:]), match[1], match[2]))
    starts.sort()
    sections = {
        "CAPABILITY OF THE WHOLE SYSTEM": "new_capability",
        "SUBSTITUTION OR SIMPLER DESIGN": "alternative",
        "COMPONENTS AND COUNT": "components_and_count",
        "SUPPORT SOFTWARE AND ADDITIONAL CONTROLS": "support_and_controls",
        "MINIMUM TEST": "minimum_test",
        "TRADEOFF AND TRUST BOUNDARY": "tradeoff_and_trust_boundary",
        "EVIDENCE SCOPE": "evidence_scope",
    }
    records = []
    for index, (start, identifier, title) in enumerate(starts):
        end = starts[index + 1][0] if index + 1 < len(starts) else max(split_ref(ref)[1] for ref in book.sheets[sheet]) + 1
        record = {"id": identifier, "title": title, "objective": book.value(sheet, f"B{start + 1}")}
        locations = {"id": f"B{start}", "title": f"B{start}", "objective": f"B{start + 1}"}
        for row in range(start + 2, end):
            for column in ("B", "J"):
                label = book.value(sheet, f"{column}{row}")
                if isinstance(label, str) and label in sections:
                    field = sections[label]
                    record[field] = book.value(sheet, f"{column}{row + 1}")
                    locations[field] = f"{column}{row + 1}"
            stage_label = book.value(sheet, f"B{row}")
            if isinstance(stage_label, str) and stage_label.startswith(("MODEL ", "LEARNED ")) and "AND OUTPUT" in stage_label:
                record["stage_layout"] = stage_label
                locations["stage_layout"] = f"B{row}"
                record["stages"] = [
                    {"text": book.value(sheet, f"{column}{row + 1}"), "source_cell": f"{column}{row + 1}"}
                    for column in (column_label(number) for number in range(2, 18))
                    if book.value(sheet, f"{column}{row + 1}")
                ]
                record["flow_note"] = book.value(sheet, f"B{row + 6}")
                locations["flow_note"] = f"B{row + 6}"
            value = book.value(sheet, f"B{row}")
            if isinstance(value, str) and value.startswith("Sources:"):
                record["source_ids"] = "; ".join(reference_ids(value))
                locations["source_ids"] = f"B{row}"
        missing = (set(sections.values()) | {"stages", "stage_layout", "flow_note", "source_ids"}) - record.keys()
        if missing:
            raise ValueError(f"Stack {identifier} is missing labeled fields: {sorted(missing)}")
        record.update(source_sheet=sheet, source_row=start, source_cells=locations)
        records.append(record)
    return records, {"source_sheet": sheet, "provenance": "Each record includes source_cells. Stages retain their own source_cell."}


def pair_coverage(models: list[dict[str, Any]], patterns: list[dict[str, Any]]) -> list[dict[str, Any]]:
    order = {model["id"]: position for position, model in enumerate(models)}
    pairs: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for pattern in patterns:
        a, b = pattern["family_a"], pattern["family_b"]
        if a not in order or b not in order:
            raise ValueError(f"Unknown family in {pattern['id']}: {a!r}, {b!r}")
        pair = tuple(sorted((a, b), key=order.__getitem__))
        pairs.setdefault(pair, []).append(pattern)
    result = []
    for a, b in combinations_with_replacement(order, 2):
        matching = pairs.get((a, b), [])
        result.append({
            "family_a": a, "family_b": b, "documented_idea_count": len(matching),
            "pattern_ids": [pattern["id"] for pattern in matching],
            "demonstrated_count": sum(pattern["evidence"] == "Demonstrated" for pattern in matching),
            "extension_count": sum(pattern["evidence"] == "Extension" for pattern in matching),
            "hypothesis_count": sum(pattern["evidence"] == "Hypothesis" for pattern in matching),
        })
    return result


def build_data(book: Workbook) -> tuple[dict[str, list[dict[str, Any]]], dict[str, Any]]:
    datasets: dict[str, list[dict[str, Any]]] = {}
    schemas: dict[str, Any] = {}
    for table, name in TABLES.items():
        datasets[name], schemas[name] = book.rows(table)
    all_patterns = datasets["patterns"]
    datasets["patterns"] = [row for row in all_patterns if row.get("title")]
    datasets["custom_slots"] = [row for row in all_patterns if not row.get("title")]
    schemas["custom_slots"] = dict(schemas["patterns"])
    schemas["patterns"]["selection"] = "Rows with a nonblank title. Reserved rows are in custom_slots."
    schemas["custom_slots"]["selection"] = "Rows whose title is blank; these are not documented ideas."
    for row in datasets["references"]:
        serial = row["reviewed"]
        row["reviewed_excel_serial"] = serial
        row["reviewed"] = excel_datetime(serial, book.date_1904) if isinstance(serial, (int, float)) else serial
    schemas["references"]["reviewed_conversion"] = "reviewed is a timezone-unspecified ISO 8601 datetime; reviewed_excel_serial preserves the original value."
    datasets["stacks"], schemas["stacks"] = stack_records(book)
    datasets["pair_coverage"] = pair_coverage(datasets["models"], datasets["patterns"])
    schemas["pair_coverage"] = {
        "derived_from": ["models", "patterns"],
        "meaning": "One row per unordered family pair including the diagonal. Counts are documented ideas, not compatibility, quality or market coverage.",
        "source_provenance": "pattern_ids resolve to patterns.json; its source_row and the field columns identify exact workbook cells.",
    }
    schema = {
        "schema_version": 1,
        "source_of_truth": "workbook/AI_Combination_Studio.xlsx",
        "field_naming": "Original native-table headers normalized to lowercase snake_case; original headers and column letters are retained below.",
        "cell_provenance": "For a native-table record, combine a field's column with source_row on source_sheet. Example: patterns.new_capability uses column H, so N01 source_row 7 is 'Pattern Data'!H7.",
        "value_rules": {"blank": None, "zero": 0, "formulas": "Saved cached values only; formulas are not recalculated.", "source_ids": "Semicolon-separated reference IDs as recorded in the workbook.", "csv_nested_values": "Lists and objects are JSON-encoded inside CSV fields."},
        "excluded": "Workbench contains user assessments rather than reference records and is not exported. The XLSX itself still contains that sheet.",
        "datasets": schemas,
    }
    return datasets, schema


def json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")


def csv_bytes(records: list[dict[str, Any]], fields: list[str] | None = None) -> bytes:
    buffer = io.StringIO(newline="")
    fields = fields or list(dict.fromkeys(key for record in records for key in record))
    writer = csv.DictWriter(buffer, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    for record in records:
        writer.writerow({key: json.dumps(value, ensure_ascii=False, separators=(",", ":")) if isinstance(value, (dict, list)) else value for key, value in record.items()})
    return buffer.getvalue().encode("utf-8")


def generate_files(workbook: Path) -> tuple[dict[str, bytes], Workbook, dict[str, list[dict[str, Any]]]]:
    book = Workbook(workbook)
    datasets, schema = build_data(book)
    files = {"schema.json": json_bytes(schema)}
    for name, records in datasets.items():
        files[name + ".json"] = json_bytes(records)
        fields = list(schema["datasets"][name].get("columns", {})) + ["source_sheet", "source_table", "source_row"] if name not in ("stacks", "pair_coverage") else None
        if name == "references":
            fields.append("reviewed_excel_serial")
        files[name + ".csv"] = csv_bytes(records, fields)
    formula_cells = [cell for sheet in book.sheets.values() for cell in sheet.values() if cell.formula is not None]
    manifest = {
        "schema_version": 1,
        "workbook": {"path": "workbook/AI_Combination_Studio.xlsx", "sha256": hashlib.sha256(workbook.read_bytes()).hexdigest(), "size_bytes": workbook.stat().st_size, "content_version_label": book.value("Discover", "B3")},
        "exporter": "scripts/export_workbook.py; Python 3.10+ standard library",
        "sheets": [{"name": name, "state": book.sheet_states[name]} for name in book.sheets],
        "counts": {name: len(records) for name, records in datasets.items()},
        "evidence_counts": dict(sorted(Counter(row["evidence"] for row in datasets["patterns"]).items())),
        "covered_unordered_pairs": sum(row["documented_idea_count"] > 0 for row in datasets["pair_coverage"]),
        "formula_cells": len(formula_cells),
        "formula_cells_without_cached_value_element": sum(not cell.has_cache for cell in formula_cells),
        "limits": ["Exports use stored cell values and formula caches; they do not run Excel.", "Structural validation does not establish the scientific truth of a claim, the correctness of a citation, or an implemented system's performance.", "Potential, feasibility and evidence remain separate. Pair counts are coverage of this collection."],
        "files": {name: {"sha256": hashlib.sha256(content).hexdigest(), "size_bytes": len(content)} for name, content in sorted(files.items())},
    }
    files["manifest.json"] = json_bytes(manifest)
    return files, book, datasets


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, default=DEFAULT_WORKBOOK)
    parser.add_argument("--output", type=Path, default=ROOT / "data")
    parser.add_argument("--check", action="store_true", help="Check generated bytes without writing; exit 1 if files are missing or stale.")
    args = parser.parse_args()
    try:
        files, _, datasets = generate_files(args.workbook)
        if args.check:
            stale = [name for name, content in files.items() if not (args.output / name).is_file() or (args.output / name).read_bytes() != content]
            if stale:
                print("Missing or stale generated files: " + ", ".join(stale), file=sys.stderr)
                return 1
            print(f"All {len(files)} generated files match the workbook.")
        else:
            args.output.mkdir(parents=True, exist_ok=True)
            for name, content in files.items():
                (args.output / name).write_bytes(content)
            print(f"Exported {len(datasets['patterns'])} ideas, {len(datasets['models'])} families and {len(datasets['stacks'])} stacks into {len(files)} files.")
        return 0
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, ET.ParseError) as error:
        print(f"Export failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
