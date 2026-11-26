#!/usr/bin/env python3
"""Check reference integrity and export freshness; does not recalculate Excel."""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

from export_workbook import DEFAULT_WORKBOOK, ROOT, Workbook, column_label, generate_files, reference_ids


def validate(book: Workbook, data: dict[str, list[dict]]) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    notes: list[str] = []

    def require(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    id_sets: dict[str, set[str]] = {}
    for name, key in (("models", "id"), ("support_roles", "id"), ("patterns", "id"), ("custom_slots", "id"), ("references", "reference"), ("stacks", "id"), ("legacy_references", "old_id")):
        ids = [record.get(key) for record in data[name]]
        require(all(isinstance(identifier, str) and identifier for identifier in ids), f"{name}: missing or non-text ID")
        duplicates = [identifier for identifier, count in Counter(ids).items() if count > 1]
        require(not duplicates, f"{name}: duplicate IDs {duplicates}")
        id_sets[name] = set(ids)
    require(not id_sets["patterns"] & id_sets["custom_slots"], "Authored patterns overlap reserved IDs")

    for name in ("models", "patterns", "stacks"):
        for record in data[name]:
            refs = reference_ids(record.get("source_ids"))
            require(bool(refs), f"{name}/{record['id']}: no source reference IDs")
            missing = sorted(set(refs) - id_sets["references"])
            require(not missing, f"{name}/{record['id']}: unknown references {missing}")

    required_fields = ("title", "family_a", "family_b", "mechanism", "phase", "new_capability", "a_alone", "b_alone", "coupling", "required_access", "evidence", "evidence_scope", "alternative", "minimum_experiment", "success_criterion", "trust_boundary", "main_caveat")
    for record in data["patterns"]:
        identifier = record["id"]
        for field in required_fields:
            require(record.get(field) not in (None, ""), f"{identifier}: missing {field}")
        for field in ("family_a", "family_b"):
            require(record.get(field) in id_sets["models"], f"{identifier}: unknown {field}")
        require(record["evidence"] in {"Demonstrated", "Extension", "Hypothesis"}, f"{identifier}: invalid evidence label")
        require(record["phase"] in {"Training", "Inference", "Both"}, f"{identifier}: invalid phase")
        require(record["mechanism"] in {"Pipeline", "Routing", "Fusion", "Feedback loop", "Training", "Learned interface", "Gradient guidance", "Planner-executor"}, f"{identifier}: invalid mechanism")
        require(record["design_direction"] in {"Modular", "Converging", "Research"}, f"{identifier}: invalid design direction")
        require(record["action_boundary"] in {"Yes", "No", "Conditional"}, f"{identifier}: invalid action boundary")
        for field in ("potential", "feasibility"):
            require(type(record[field]) is int and record[field] in range(4), f"{identifier}: {field} must be an integer from 0 to 3")
        card_row = record["card_row"]
        card_title = book.value("Idea Lab", f"B{card_row}")
        require(isinstance(card_title, str) and card_title.startswith(identifier + "  "), f"{identifier}: linked idea-card title/cache does not match")

    for reference in data["references"]:
        url = urlparse(reference["primary_source_url"] or "")
        require(url.scheme in {"http", "https"} and bool(url.netloc), f"{reference['reference']}: malformed source URL")
    for judgment in data["legacy_judgments"]:
        current = re.findall(r"\b(?:N|E|U)\d{2}\b", judgment.get("current_idea_ids") or "")
        require(not set(current) - (id_sets["patterns"] | id_sets["custom_slots"]), f"Legacy {judgment['original_pair']}: unknown current idea ID")

    assessments, _ = book.rows("Assessments")
    assessment_ids = [row["id"] for row in assessments]
    require(len(assessment_ids) == len(set(assessment_ids)), "Workbench: duplicate assessment IDs")
    require(set(assessment_ids) == id_sets["patterns"] | id_sets["custom_slots"], "Workbench rows do not cover every idea/reserved slot exactly once")
    personal_fields = ("your_potential", "your_feasibility", "your_stage", "observed_outcome", "your_decision", "your_notes", "review_date", "your_evidence_link")
    populated = [(row["id"], field) for row in assessments for field in personal_fields if row.get(field) not in (None, "")]
    if populated:
        notes.append(f"Workbook has {len(populated)} populated personal assessment fields; inspect them before a public release. Their values are excluded from reference exports.")

    # The Pair Map is checked against independent counts, including same-family
    # pairs counted once. Only the current saved filter is inspected.
    evidence_filter = book.value("Pair Map", "B6")
    expected = Counter()
    for pattern in data["patterns"]:
        if evidence_filter in (None, "", "Any", pattern["evidence"]):
            expected[tuple(sorted((pattern["family_a"], pattern["family_b"])))] += 1
    if evidence_filter not in (None, "", "Any", "Demonstrated", "Extension", "Hypothesis"):
        errors.append(f"Unknown Pair Map evidence filter: {evidence_filter}")
    for row_offset, model in enumerate(data["models"], start=10):
        require(book.value("Pair Map", f"B{row_offset}") == model["id"], f"Pair Map row {row_offset} family ordering differs from Models")
        for col_offset, other in enumerate(data["models"], start=5):
            reference = f"{column_label(col_offset)}{row_offset}"
            count = expected[tuple(sorted((model["id"], other["id"])))]
            require(book.value("Pair Map", reference) == count, f"Pair Map!{reference}: cached count differs from pattern records")

    formula_count = 0
    missing_cache_count = 0
    for sheet_name, cells in book.sheets.items():
        shared_masters = {cell.formula_attributes.get("si") for cell in cells.values() if cell.formula and cell.formula_attributes and cell.formula_attributes.get("t") == "shared"}
        for reference, cell in cells.items():
            if cell.data_type == "e":
                errors.append(f"{sheet_name}!{reference}: cached Excel error {cell.value}")
            if cell.formula is not None:
                formula_count += 1
                missing_cache_count += not cell.has_cache
                require("#REF!" not in cell.formula, f"{sheet_name}!{reference}: broken formula reference")
                if cell.formula_attributes and cell.formula_attributes.get("t") == "shared":
                    require(cell.formula_attributes.get("si") in shared_masters, f"{sheet_name}!{reference}: missing shared-formula master")
            if isinstance(cell.value, str):
                require(not re.search(r"(?:[A-Za-z]:[\\/]Users[\\/]|file:///|/Users/|/home/[^ /]+/|/workspace/)", cell.value), f"{sheet_name}!{reference}: contains a local machine path")
    require(not book.has_absolute_path_metadata, "Workbook contains saved local absolute-path metadata (absPath)")
    if "docMetadata/LabelInfo.xml" in book.package_names:
        notes.append("Sensitivity-label metadata is present and preserved. The owner must confirm public-sharing suitability before publication; this is separate from data-integrity validation.")
    require(not any(name.endswith("vbaProject.bin") for name in book.package_names), "Workbook contains a VBA project")
    require(not any(name.startswith("xl/externalLinks/") for name in book.package_names), "Workbook contains external workbook links")
    require(missing_cache_count == 0, f"{missing_cache_count} formula cells have no cached value element")
    notes.append(f"Inspected {formula_count:,} saved formula cells, native table relationships and all {len(data['models']) ** 2:,} Pair Map cells. No formulas were recalculated.")
    notes.append("Source URL syntax and reference IDs were checked. Source pages and scientific claims were not re-verified by this script.")
    return errors, notes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, default=DEFAULT_WORKBOOK)
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    args = parser.parse_args()
    try:
        expected_files, book, data = generate_files(args.workbook)
        errors, notes = validate(book, data)
        for name, expected in expected_files.items():
            path = args.data / name
            if not path.is_file() or path.read_bytes() != expected:
                errors.append(f"Missing or stale export: data/{name}")
    except Exception as error:
        print(f"Validation could not complete: {type(error).__name__}: {error}", file=sys.stderr)
        return 1
    for note in notes:
        print("NOTE: " + note)
    if errors:
        for error in errors:
            print("FAIL: " + error, file=sys.stderr)
        print(f"Validation failed with {len(errors)} issue(s).", file=sys.stderr)
        return 1
    print(f"PASS: {len(data['patterns'])} ideas, {len(data['models'])} families, {len(data['stacks'])} stacks, {len(data['references'])} references; all generated files are current.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
