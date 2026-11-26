# Contributing to AI Combination Studio

The studio explores what model roles can create together, which mechanism makes the combination work, and how to test its value. Contributions are most useful when they make a proposal more precise or its evidence easier to assess.

You can contribute without editing Excel. Open an issue to propose an idea, challenge a claim, or describe a workbook problem. Include the relevant stable ID and source links so the discussion stays attached to the right record.

## What to contribute

| Contribution | What helps reviewers |
|---|---|
| New combination | The capability, participating roles, coupling mechanism, evidence and smallest useful experiment. |
| Evidence correction | The exact claim, what the source actually establishes, and the proposed correction. |
| Better evaluation | A stronger baseline, an ablation, an observable success criterion or a useful counterexample. |
| Workbook fix | Sheet and cell or record ID, steps to reproduce, expected behavior and the spreadsheet application used. |
| Tooling or documentation | The problem for users, the proposed change and a check that demonstrates the improvement. |

## Propose a combination

Explain what the combination enables. A connection between two models needs a reason to exist. Describe what passes between the components: tokens, embeddings, gradients, plans, actions, scores, retrieved evidence or another representation. Say whether the coupling acts during training, inference or both.

Choose families by the roles they play in the proposed design. Family categories overlap; they are not independent model checkpoints. The six support roles are a separate register. Two components from the same family can have different jobs and form a substantive combination.

Keep these three judgments separate:

- **Potential:** the added capability for the intended use case. A score of 3 means a capability absent from the isolated components, not a claim of scientific novelty.
- **Feasibility:** the work needed for the intended implementation. A score of 3 does not establish production readiness.
- **Evidence:** whether the named mechanism has a demonstrated precedent, is an extension, or remains a hypothesis.

Do not collapse these judgments into an overall score. Explain any proposed rating in words.

## State what the evidence supports

Use primary sources where possible. Identify the part of the source that supports the mechanism and the parts of your proposal that go beyond it. A paper demonstrating one trained interface does not establish that arbitrary replacement models will work through that interface.

The reference evidence labels mean:

| Label | Meaning |
|---|---|
| Demonstrated | A named precedent implements the core mechanism. |
| Extension | The idea adapts a demonstrated mechanism; the particular adaptation or benefit remains unproven. |
| Hypothesis | Related ingredients exist, but the proposed coupling and gain have not been established here. |

Include negative results, limits and counterexamples when they affect the claim. A successful personal experiment belongs in the Workbench record with its setup and outcome. Its **Validated locally** status does not automatically change the reference evidence label.

## Make the evaluation useful

Describe the simplest design the combination should beat. Consider the relevant component alone, a straightforward pipeline, and an integrated model that already provides the capability. Include an ablation that tests whether the proposed connection actually contributes. For example, compare a learned bridge with a frozen or random bridge, or compare a meaningful dependency graph with shuffled edges.

Use a concrete success criterion and a task-appropriate budget for comparison. Report the dataset or environment, model versions, evaluation conditions and observed result. Keep a proposed experiment distinct from one you have run.

## Editing the workbook and exported data

The source of truth is [workbook/AI_Combination_Studio.xlsx](workbook/AI_Combination_Studio.xlsx). The CSV and JSON files in `data/` are generated views for review and reuse. Do not edit them independently.

1. Create a branch or fork for your change.
2. Make intentional reference changes in the workbook. Keep personal ratings and experiment notes in **Workbench** unless you are submitting them explicitly as an example.
3. Preserve stable IDs and source IDs. The ten `U01`–`U10` slots are already linked to cards and controls. Adding records beyond those slots requires extending the fixed ranges and linked views.
4. Recalculate and save the changed workbook in Excel, then verify affected formulas, filters, dropdowns, links and charts. Microsoft Excel is the primary format; compatibility with another application should be demonstrated. The exporter reads saved formula results, so exporting before recalculation can preserve stale values.
5. Regenerate the exports and run the repository checks from the repository root:

```bash
python3 scripts/export_workbook.py
python3 scripts/validate_repository.py
```

The tools require Python 3.10 or newer and no third-party Python packages. On Windows, use `py -3` in place of `python3`.

For a tooling change, run the targeted tests:

```bash
python3 -m unittest discover -s tests -v
```

To check generated-data freshness without writing files:

```bash
python3 scripts/export_workbook.py --check
```

The checks inspect workbook structure, references, saved values and generated-file consistency. They do not recalculate Excel, run the proposed experiments or independently verify every cited paper. Describe any application checks you performed separately in the pull request.

## Pull requests

Explain the problem, the change and its effect on users. Identify affected record IDs, source IDs and sheets. Include regenerated exports when the workbook changes so reviewers can inspect a text diff alongside the binary workbook. Describe any untested application behavior rather than implying a broader verification.

Read the license scope in [LICENSE](LICENSE) before contributing. Use original material or material whose reuse terms you can satisfy, preserve required attribution, and keep third-party publications under their own terms.
