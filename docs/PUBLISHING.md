# Maintaining and publishing AI Combination Studio

AI Combination Studio is published at [quillswingingcyberscribbler/ai-combination-studio](https://github.com/quillswingingcyberscribbler/ai-combination-studio). Its first public release, [v2.0.0](https://github.com/quillswingingcyberscribbler/ai-combination-studio/releases/tag/v2.0.0), was published on **26 November 2026**.

This guide explains how to maintain the project and publish future versions. For instructions on using the workbook, see the [user guide](USER_GUIDE.md). Download published versions from [Releases](https://github.com/quillswingingcyberscribbler/ai-combination-studio/releases).

## Branches, tags and releases

| Item | Purpose |
|---|---|
| `main` | The working branch, which continues to receive updates. |
| A version tag, such as `v2.0.1` | Identifies the exact commit used for a published version. |
| A GitHub Release | Presents the release notes and downloadable workbook for that tag. |

Use the version number as the release tag and `main` as the target branch. Choose a new, unused tag for each release. For example, `v2.0.1` could contain compatible corrections, while `v2.1.0` could add features or reference material.

Ordinary documentation updates can be committed to `main` between releases. They do not require moving an existing version tag.

## 1. Prepare and validate the changes

Start from an up-to-date checkout of the repository. The authoritative workbook is [workbook/AI_Combination_Studio.xlsx](../workbook/AI_Combination_Studio.xlsx); the files in `data/` are generated from it.

For workbook changes, recalculate and save the file in Excel before exporting. Review the Workbench and custom slots for personal or organisation-specific information intended only for private use. Any classification or sharing restrictions must permit public distribution.

Run the following from the repository root after changing the workbook:

```bash
python3 scripts/export_workbook.py
```

Then run the repository checks:

```bash
python3 scripts/validate_repository.py
python3 -m unittest discover -s tests -v
```

The tools require Python 3.10 or newer and use its standard library. On Windows, use `py -3` in place of `python3`.

Validation checks workbook structure, saved formula results, reference consistency and export freshness. It does not recalculate Excel, assess publication permissions or independently verify the research claims. See [Validation](VALIDATION.md) for the scope of these checks.

## 2. Prepare the release information

For a new release:

- Record the changes and publication date in [CHANGELOG.md](../CHANGELOG.md).
- Update `version` and `date-released` in [CITATION.cff](../CITATION.cff) for the version being published.
- Write release notes in `docs/releases/`, using a matching filename such as `v2.0.1.md`. The [v2.0.0 notes](releases/v2.0.0.md) provide an example.
- Update affected documentation and previews. Keep the workbook's content review date distinct from the release date.

Review the changes, then commit the workbook, regenerated exports and related documentation together. Push them to `main`, or merge them through a pull request. Wait for **Validate workbook and exports** to pass on the resulting `main` commit you intend to release. The [Actions page](https://github.com/quillswingingcyberscribbler/ai-combination-studio/actions) shows the result and commit identifier.

## 3. Publish a release through GitHub

1. Open [Releases](https://github.com/quillswingingcyberscribbler/ai-combination-studio/releases) and choose **Draft a new release**.
2. In **Choose a tag**, enter the new version, for example `v2.0.1`, and select **Create new tag**.
3. Set **Target** to `main`. Before publishing, confirm its latest commit has passed validation.
4. Use a matching title, such as **AI Combination Studio v2.0.1**, and paste that version's release notes.
5. Attach `AI_Combination_Studio.xlsx` from `workbook/AI_Combination_Studio.xlsx` at that same validated commit. Download it from that commit's file page.
6. For a normal release, leave **Pre-release** unchecked and select **Set as latest release** if shown. Use the prerelease option for an intentional preview.
7. Review the tag, notes and attachment, then click **Publish release**. Use **Save draft** if the release is still being assembled.

GitHub also supplies source archives for the tagged repository. The separately attached workbook gives visitors a direct Excel download. See [GitHub's release instructions](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository) for the current interface.

After publication, check the release page and download the workbook. Its SHA-256 must match `workbook.sha256` in the tagged version of `data/manifest.json`.

Preserve published version tags and workbook assets as stable snapshots. Distribute changed release contents under a new version. Documentation can continue evolving on `main`.

## If validation reports a stale manifest

`data/manifest.json` records the fingerprint of the exact workbook file. Even a metadata-only change can alter that fingerprint while leaving every worksheet unchanged.

Regenerate the exports from the exact workbook intended for the repository, run validation, and commit the resulting changes. The export command in step 1 refreshes the manifest automatically. If only workbook metadata changed, the manifest may be the only export that differs.

The release attachment must contain those same validated workbook bytes. A matching filename alone does not establish that the files are identical.

## Licensing

The established license allocation is:

- **CC BY 4.0:** original workbook content, documentation, diagrams and exported data.
- **MIT:** scripts, tests, workflow and template code, and root tooling configuration.

See [LICENSE](../LICENSE) for the precise scope and [LICENSES](../LICENSES/) for the full terms. Referenced publications, external models and other third-party material retain their own rights and terms.

## Repository presentation

Update the description and topics through the gear beside **About** on the repository homepage. The settings recorded in `.github/repository-settings.json` are a reference; GitHub does not apply that file automatically.

The social preview image is [docs/images/social-preview.png](images/social-preview.png). Set or replace it under **Settings → Social preview → Edit → Upload an image**, following [GitHub's social-preview instructions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview).

