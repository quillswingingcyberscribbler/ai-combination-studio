# Reference data

These CSV and JSON files are reproducible exports of [the workbook](../workbook/AI_Combination_Studio.xlsx). Edit the workbook first, then regenerate the exports. The workbook remains the source of truth.

| Dataset | Contents |
| --- | --- |
| `models` | Overlapping model-family lenses, interfaces, access and caveats |
| `support_roles` | Supporting components such as routers, adapters and execution gates |
| `patterns` | Authored combination ideas, their mechanisms, separate judgments and evidence scopes |
| `custom_slots` | Reserved idea rows with blank titles; excluded from idea and coverage counts |
| `references` | Current source register, claim scope and review dates |
| `stacks` | Complete system examples, stages, alternatives and minimum tests |
| `pair_coverage` | All unordered family pairs, including same-family pairs, with documented idea counts |
| `legacy_judgments` | Retired scores and original narratives; these do not drive the current views |
| `legacy_references` | Original source register, retained for history |

Each dataset is available as UTF-8 CSV and JSON. JSON preserves numbers, `null` and nested structures. CSV uses empty fields for missing values and JSON-encodes nested lists or objects. The files use LF line endings and no byte-order mark; when opening a CSV in Excel, choose UTF-8 in the text import dialog.

## Trace a value to its cell

Every native-table row includes `source_sheet`, `source_table` and `source_row`. [schema.json](schema.json) maps each exported field to its original header and Excel column. For example, `N01` has `source_row: 7`; its `new_capability` field maps to column H, giving `'Pattern Data'!H7`. Stack records include explicit `source_cells` because they come from visual cards rather than a native table.

Source references remain semicolon-separated IDs so they retain the workbook's wording and order. In `references`, `reviewed` is an ISO 8601 datetime without an assigned timezone; `reviewed_excel_serial` preserves the original Excel number.

## Regenerate and verify

From the repository root, with Python 3.10 or later:

```bash
python3 scripts/export_workbook.py
python3 scripts/validate_repository.py
python3 -m unittest discover -s tests -v
```

On Windows, `py -3` can replace `python3`. No packages need to be installed. To check freshness without writing files:

```bash
python3 scripts/export_workbook.py --check
```

[manifest.json](manifest.json) records the workbook checksum, counts and per-file checksums. The scripts never modify the workbook. Their output uses saved formula caches, so recalculate and save in Excel after editing the workbook and before exporting.

## Interpretation

Potential, feasibility and evidence are separate fields. No overall score is derived. A pair count of zero means this collection has no documented idea for that pair. It does not establish incompatibility or an opportunity that no one else has explored. `Demonstrated` refers to a named precedent's core mechanism within the stated evidence scope.

Workbench contains the user's assessments and is excluded from these reference exports. A shared XLSX still contains that sheet, so use a separate personal copy for private assessments. Structural validation checks identifiers, references, stored formula errors, cached pair counts and export freshness; it does not run Excel or verify scientific claims and external pages.
