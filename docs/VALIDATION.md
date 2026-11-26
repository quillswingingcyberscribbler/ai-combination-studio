# Validation and preparation record

This record describes the checks performed while preparing v2.0.0 on **26 November 2026**. The workbook's own content-review date is **25 November 2026**. The package is prepared for publication; no GitHub repository, release or hosted CI run is asserted here.

## Workbook preservation

The release copy preserves the supplied workbook's cells, formulas, cached results, formatting, tables, chart, dropdowns, navigation and source references. The sole content-part change removes the saved local-folder metadata element from `xl/workbook.xml`. This element recorded a folder on the author's computer.

Every other ZIP entry inside the XLSX was compared with the supplied file and is byte-identical. This includes all worksheet XML, shared strings, styles and sensitivity-label metadata. The ZIP container was repacked, so the file's size and SHA-256 changed. The current checksum is recorded in [`data/manifest.json`](../data/manifest.json).

The metadata utility does not strip author attribution or sensitivity labels. The retained label's meaning and public-sharing suitability must be confirmed by the owner before upload; see [Publishing](PUBLISHING.md).

## Checks completed

| Check | Result for the prepared workbook |
| --- | --- |
| Model families and supporting roles | 35 family IDs and 6 separate supporting-role IDs |
| Curated ideas | 42 records with valid family and reference IDs |
| Evidence distribution | 29 Demonstrated, 10 Extension, 3 Hypothesis |
| Custom slots | 10 reserved records, with linked cards and assessment rows |
| Stack records | 10 complete architectures, including parallel branches and feedback layouts |
| Source register | 90 reference records with syntactically valid HTTP(S) links |
| Pair Map | All 1,225 saved cells agree with independently counted idea records for the saved filter |
| Unordered pair export | 630 pairs including same-family pairs; 35 have one or more documented ideas |
| Saved formulas | 3,857 formula cells inspected; no cached Excel error cells or missing cache elements |
| Export freshness | All 20 generated CSV/JSON/schema/manifest files match the workbook |
| User assessment fields | No personal overrides, stages, outcomes, decisions, notes, dates or evidence links in the release copy |
| Package features | No VBA, external workbook links, comments, connection strings or embedded objects found in the supplied copy |
| Maintenance-tool tests | 14 focused tests pass |

The exporter keeps original reference wording, distinct evidence and rating fields, numeric zeros, missing values and source locations. Workbench assessments are excluded from the exported reference datasets. The XLSX still contains that worksheet.

## Reproduce the repository checks

From the repository root, with Python 3.10 or newer:

```bash
python3 scripts/export_workbook.py --check
python3 scripts/validate_repository.py
python3 -m unittest discover -s tests -v
```

On Windows, use `py -3` instead of `python3`. The scripts use only the Python standard library and make no network requests.

The GitHub Actions workflow runs the validator and tests on pushes and pull requests. It has read-only repository permission and uses the official [checkout action](https://github.com/actions/checkout) with credential persistence disabled. A successful local run is not a claim that this workflow has already run on GitHub.

## Visual checks

The Discover view, N01 idea card and ST01 stack card were rendered from the workbook and inspected for legibility. Those previews are included in `docs/images/`. The social-preview graphic was inspected at its exported size of 1280 × 640 pixels.

The previews are documentation illustrations of the supplied workbook. They are not screenshots of a separate browser application, nor a full interactive test in Microsoft Excel.

## Limits of these checks

The Python tools parse the XLSX package and saved values. They do not run an Excel calculation engine, establish whether every cached value is current after a future edit, or exercise every dropdown and navigation action in Excel. They cannot establish the truth of a scientific claim or whether an experiment was well designed.

Source IDs and URL syntax were checked. The 90 referenced records were not independently re-researched during repository preparation. The workbook records the earlier content-review date and evidence scope.

Microsoft Excel remains the primary experience. Google Sheets and LibreOffice behavior has not been verified. After future workbook edits, recalculate and save in Excel, inspect affected behavior, regenerate the exports and run the repository checks.

## Prepare a later copy with local-folder metadata

Saving in Excel may add a local-folder path. The package includes a narrowly scoped utility:

```bash
python3 scripts/sanitize_metadata.py working/edited.xlsx working/prepared.xlsx
```

The source and output must differ. The utility recognizes only an `absPath`-only metadata wrapper, refuses unfamiliar structures, and verifies that unrelated package entries remain unchanged. It reports what it removed without printing the folder's value. Review the separate output before replacing the reference workbook, then regenerate the exports. It does not resolve or bypass sensitivity labels.
