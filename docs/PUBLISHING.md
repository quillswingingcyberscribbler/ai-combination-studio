# Publishing AI Combination Studio

This package is prepared for `quillswingingcyberscribbler/ai-combination-studio`. It has not been uploaded or published. The proposed release is **v2.0.0**, following the workbook's **Version 2**. The workbook content review is dated **25 November 2026**; this repository package was prepared on **26 November 2026**.

## Before uploading

**Verify the workbook's sensitivity label.** The file retains a Microsoft sensitivity-label record. Its name and meaning are not stored in the available metadata, so the package cannot establish whether it permits public sharing. Open the workbook in the appropriate Microsoft environment and verify its classification with the responsible owner or administrator. Do not remove or relabel this record as a way around the check. Preparation removed only the saved local folder path, not the sensitivity label.

**Licensing is finalized.** Matthias Muhlert approved **CC BY 4.0** for original workbook content, documentation, diagrams and exported data, and **MIT** for scripts, tests, workflow and template code, and root tooling configuration on **26 November 2026**. The package already contains the final notices; no license edits are needed before upload. See [LICENSE](../LICENSE) for the exact scope and the complete terms in [LICENSES](../LICENSES/). Referenced publications and external models retain their own terms.

License approval does not change the workbook's classification. The sensitivity-label check remains separate.

## Check the prepared files

Unpack the project and open a terminal in its root directory. Python 3.10 or newer is sufficient for the export and checks; there are no third-party Python dependencies.

```bash
python3 scripts/export_workbook.py --check
python3 scripts/validate_repository.py
python3 -m unittest discover -s tests -v
```

These commands work in Git Bash or a POSIX shell where `python3` is available. On Windows, use `py -3` instead of `python3`.

If you intentionally change the workbook, recalculate and save it in Excel first. The exporter reads saved formula results. Then regenerate the exports before validating:

```bash
python3 scripts/export_workbook.py
python3 scripts/validate_repository.py
```

The checks inspect structure, references, saved values and export consistency. They do not recalculate Excel or establish the scientific validity of the proposed combinations.

When the release date is known, replace the **Unreleased** state in [CHANGELOG.md](../CHANGELOG.md) with that date. Add `date-released` to `CITATION.cff` if desired. The content review date and preparation date remain separate from the publication date.

## Publish with GitHub CLI

This route requires Git and [GitHub CLI](https://cli.github.com/) on your computer. Use your usual Git commit identity. If Git asks for a name or email, configure the identity you want for this repository; there is no need to change your global settings.

Check the authenticated account:

```bash
gh auth status --hostname github.com
gh api user --jq .login
```

The account should be `quillswingingcyberscribbler`. If authentication is absent, use GitHub CLI's [browser login flow](https://cli.github.com/manual/gh_auth_login):

```bash
gh auth login --hostname github.com --git-protocol https --web --scopes workflow
gh auth setup-git
```

The `workflow` scope permits the new repository's GitHub Actions file to be uploaded. If an existing GitHub CLI login lacks that scope, add it with `gh auth refresh --hostname github.com --scopes workflow`. See GitHub's [OAuth scope definitions](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps) and the [refresh command](https://cli.github.com/manual/gh_auth_refresh).

After verifying the label permits public sharing, initialize and commit the unpacked project:

```bash
git init -b main
git add .
git commit -m "Prepare AI Combination Studio v2.0.0"
```

Create the public repository and push the committed project:

```bash
gh repo create quillswingingcyberscribbler/ai-combination-studio \
  --public \
  --source=. \
  --remote=origin \
  --push \
  --description "Explore how combining AI model roles can create new capabilities. An Excel studio with mechanisms, evidence, hypotheses and testable design ideas."
```

This command publishes the repository. If the name is already in use, inspect the existing repository before continuing. Do not overwrite it or force-push. The [official create command reference](https://cli.github.com/manual/gh_repo_create) describes these options.

The proposed description and topics are also recorded in [.github/repository-settings.json](../.github/repository-settings.json). That file is a suggestion; GitHub does not apply it automatically. To add the suggested topics:

```bash
gh repo edit quillswingingcyberscribbler/ai-combination-studio \
  --add-topic artificial-intelligence \
  --add-topic machine-learning \
  --add-topic ai-architecture \
  --add-topic model-composition \
  --add-topic hybrid-ai \
  --add-topic research-tools \
  --add-topic excel \
  --add-topic decision-support
```

See the [repository edit command reference](https://cli.github.com/manual/gh_repo_edit).

## Create the first release

Use the prepared [release notes](releases/v2.0.0.md). Tag the exact committed state and upload the workbook as a direct download:

```bash
git tag -a v2.0.0 -m "AI Combination Studio v2.0.0"
git push origin v2.0.0
gh release create v2.0.0 workbook/AI_Combination_Studio.xlsx \
  --repo quillswingingcyberscribbler/ai-combination-studio \
  --verify-tag \
  --title "AI Combination Studio v2.0.0" \
  --notes-file docs/releases/v2.0.0.md
```

The last command publishes the release. Add `--draft` to leave the release unpublished for review. `--verify-tag` requires the remote tag to exist. GitHub also provides source archives for the tagged repository, so users can choose between the workbook asset and the complete source package. See the official [release command](https://cli.github.com/manual/gh_release_create) and [release documentation](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases).

## Browser alternative

After verifying the label permits public sharing, create an empty repository under your account. Unpack the supplied project and choose **Add file → Upload files**. Upload the contents of the project directory with their relative paths intact. Include the GitHub configuration directory and dotfiles. Uploading only the ZIP stores an archive instead of creating the prepared repository structure.

GitHub allows up to **100 files per upload batch**, with a **25 MiB limit per file** in the browser. If necessary, upload in batches. The browser upload path does not apply `.gitattributes` rules. These limits and steps are documented in [Adding a file to a repository](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository).

After the files are committed, create a release from the repository's **Releases** section, use tag `v2.0.0`, paste the prepared notes and attach `workbook/AI_Combination_Studio.xlsx`.

## Set the social preview

Use [docs/images/social-preview.png](images/social-preview.png). Upload it in repository **Settings → Social preview → Edit → Upload an image**. Committing the image file does not set this GitHub option. GitHub accepts PNG, JPG or GIF under 1 MB and recommends **1280 × 640 pixels** for best display. See [GitHub's social-preview guide](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview).
