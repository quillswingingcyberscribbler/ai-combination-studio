# AI Combination Studio

**Explore what different AI model roles can create together, how the combination works, and which experiment would establish its value.**

![AI Combination Studio: two model roles connected through a coupling mechanism to a capability to test. 42 ideas, 35 model families and 10 architectures.](docs/images/social-preview.png)

**[Download the Excel workbook](workbook/AI_Combination_Studio.xlsx?raw=true)** · **[Start here](docs/USER_GUIDE.md)** · **[Worked examples](docs/EXAMPLES.md)** · **[Browse the data](data/README.md)**

A language model can acquire a visual interface through a learned bridge. A learned image prior can guide the creation of a three-dimensional scene. A world model can supply imagined experience for learning a control policy. These combinations involve different mechanisms, access requirements and tests. The interesting question is what the coupling adds.

AI Combination Studio is a curated Excel resource for exploring that question. It brings together model roles, concrete capability ideas, published precedents, proposed extensions and experiments. Use it to discover an unfamiliar approach, challenge an architecture, or turn an idea into a testable proposal.

The workbook is the main experience. The repository adds readable data, documentation and small maintenance tools. It does not run AI models or require an API key.

## Start in five minutes

1. **Download and open the workbook in Microsoft Excel.** Start on **Discover**. No installation or macros are needed to use it.
2. **Choose a family, a mechanism or a search term.** Open an idea by clicking its ID. Try **N02** for a learned visual interface, **N01** for image-guided 3D generation, or **N11** for a clearly marked research hypothesis.
3. **Read the full card in Idea Lab.** Look at what each component supplies, what the coupling creates, the required access, the evidence scope and the simpler alternative.
4. **Make the question your own in Workbench.** Enter your potential and feasibility judgments, adapt the experiment and success criterion, and record what happened.
5. **Compare the whole system in Stack Studio.** Ask which extra components earn their place, and whether a simpler or integrated design could achieve the same result.

Python is only needed to maintain the repository's data exports. Microsoft Excel is the primary workbook format; equivalent behavior in other spreadsheet applications has not been verified.

![Discover worksheet with family and mechanism filters, capability ideas, evidence labels and separate potential and feasibility judgments.](docs/images/discover.png)

## What is inside

| Resource | Included in workbook edition 2 |
| --- | --- |
| Capability ideas | **42** cards with mechanisms, requirements, alternatives, failure modes and proposed tests |
| Model families | **35** overlapping family lenses, plus **6** separate supporting roles |
| Complete architectures | **10** stack examples with component counts and simpler or integrated alternatives |
| Evidence | **29 Demonstrated**, **10 Extension**, **3 Hypothesis** |
| Source register | **90 reference records**, with the scope and limits of the claims they support |
| Your own ideas | **10** prepared slots, U01–U10, linked to discovery, cards and assessments |
| Historical material | Retired ratings and their narratives retained for traceability |

Counts describe the supplied reference edition. The 90 records are not necessarily 90 distinct publications. See the [export manifest](data/manifest.json) and [source register](data/references.csv) for the underlying records.

## The question behind each card

> What could these roles create together, through which mechanism, and how would we test whether the combination adds something valuable?

Each card works through the same questions:

- What can the components already do independently?
- What capability or improvement should the combination produce?
- How does information, supervision, feedback or control pass between them?
- Which model access, training and supporting software does that require?
- What does the cited evidence actually establish?
- Which simpler design should the combination beat?
- Which test could show that the coupling contributes to the result?

The mechanisms include pipelines, learned interfaces, gradient guidance, training, feedback loops, fusion, routing and planner–executor arrangements. Some operate during inference, some during learning, and some span both.

See [four worked examples](docs/EXAMPLES.md) for DreamFusion, BLIP-2, critique-guided revision and dependency-aware forecasting.

## Read the judgments correctly

**Potential, feasibility and evidence answer different questions.** The workbook keeps them separate and does not calculate an overall ranking.

| Dimension | Question | Important limit |
| --- | --- | --- |
| Potential, 0–3 | What does the combination add against the stated baseline? | A 3 means a capability absent from the stated isolated components. It does not establish research novelty. |
| Feasibility, 0–3 | What work is needed for the intended implementation? | A 3 means standard integration with suitable interfaces. It does not establish production readiness. |
| Evidence label | How far does the cited precedent support this mechanism or proposal? | Demonstrated does not mean the project author has reproduced it or that arbitrary model substitutions will work. |

**Demonstrated** identifies a published precedent for the core mechanism. **Extension** identifies an adaptation whose particular benefit remains unproven. **Hypothesis** identifies a coupling and gain that have not been established here.

The **Pair Map counts documented ideas**. A blank cell means the workbook has no documented idea for that pair under the selected filter. Same-family combinations are included. Multiple cards can describe different mechanisms for the same pair.

The [methodology](docs/METHODOLOGY.md) explains the scales, overlapping taxonomy, evidence rules, local validation and historical scores.

## Choose your route

| I want to… | Open… |
| --- | --- |
| Find a promising idea | **Discover**, then **Idea Lab** |
| Understand the coverage and gaps in this collection | **Pair Map** |
| Compare complete systems | **Stack Studio** |
| Plan and record an experiment | **Workbench** |
| Understand a family and its interface | **Model Atlas** |
| Read or challenge a claim | **Sources** and [methodology](docs/METHODOLOGY.md) |
| Reuse the reference records in another tool | [CSV and JSON exports](data/README.md) |
| Contribute an idea or correction | [Contribution guide](CONTRIBUTING.md) |

## Repository contents

| Path | Purpose |
| --- | --- |
| [`workbook/`](workbook/) | The Excel workbook, which is the authoritative content source |
| [`data/`](data/README.md) | Deterministic CSV/JSON exports with stable IDs, field provenance and checksums |
| [`docs/USER_GUIDE.md`](docs/USER_GUIDE.md) | Controls, a practical first session and troubleshooting |
| [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md) | Definitions, rating scales, evidence and evaluation principles |
| [`docs/EXAMPLES.md`](docs/EXAMPLES.md) | Four examples explaining the mechanism and the discriminating test |
| [`docs/images/`](docs/images/) | Workbook previews and the repository social-preview graphic |
| [`scripts/`](scripts/) | Export, validation and limited metadata-preparation utilities |
| [`tests/`](tests/) | Focused tests for the maintenance tools |
| [`.github/`](.github/) | Issue forms, pull-request template and validation workflow |
| [`docs/PUBLISHING.md`](docs/PUBLISHING.md) | Maintainer instructions for the prepared first release |

## Maintain the data

Use Python **3.10 or later**. No third-party packages are required.

```bash
python3 scripts/export_workbook.py
python3 scripts/validate_repository.py
python3 -m unittest discover -s tests -v
```

On Windows, `py -3` can replace `python3`.

Edit reference content in the workbook, then regenerate the exports. The validator checks IDs, references, required fields, label values, pair counts, saved formula errors and export freshness. It does **not** recalculate Excel or independently verify the research literature. See [validation scope](docs/VALIDATION.md).

## Contribute

Useful contributions include a clearer mechanism, a missing alternative, a source that changes an evidence label, a failed experiment, or a correction to a model interface. A new proposal should explain what the coupling adds and how to test it. Negative results are useful when the setup and comparison are clear.

Open an issue with a stable idea, family or source ID. For workbook changes, explain the affected sheets and include regenerated data. The [contribution guide](CONTRIBUTING.md) describes the workflow.

## Author and citation

Created and curated by **[Matthias Muhlert](https://github.com/quillswingingcyberscribbler)**.

Prepared release **v2.0.0** corresponds to **workbook edition 2**, whose content review is dated **25 November 2026**. This is the first prepared public release; no public v1 release history is implied.

For citations, use [`CITATION.cff`](CITATION.cff) and include the version or commit you used. Cite the original papers for their research results. The studio organizes and interprets those precedents; it does not claim their results as its own.

## Licensing

Original workbook content, documentation, diagrams and data are licensed under **CC BY 4.0**. Scripts, tests, workflow and template code, and root tooling configuration are licensed under **MIT**. See [LICENSE](LICENSE) for the exact scope and complete terms. Referenced papers, models, external services and trademarks retain their own terms.
