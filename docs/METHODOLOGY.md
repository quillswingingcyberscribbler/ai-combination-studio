# How to interpret AI Combination Studio

AI Combination Studio explores what model roles can create together, the mechanism that makes the combination work, and the experiment that would establish its value. A combination may add an input modality, introduce a useful learning signal, improve an existing capability, or become an integrated model after training.

The workbook is a curated design resource. Its ratings are editorial judgments, and its experiments are proposals. Published precedents, proposed extensions and local test results have separate meanings throughout the project.

This document describes workbook edition 2, packaged for the first public release as **v2.0.0**. The underlying records are available in [patterns.csv](../data/patterns.csv), [models.csv](../data/models.csv) and [references.csv](../data/references.csv).

## What the records represent

| Term | Meaning in this project | Example |
| --- | --- | --- |
| Family | A catalogue lens for a model's role, capabilities or internal properties. Families can overlap. | A small reasoning-tuned language model may fit L1, L2 and L7. |
| Role | A job within a particular design. One model can perform several roles. | Generation, critique and revision in N16. |
| Checkpoint or model implementation | The particular learned model selected for a role, with its own interface, access conditions and terms. | A named image encoder used with a particular language model. |
| Pattern | A documented coupling, its intended capability, evidence scope, requirements and proposed test. | N02 connects vision and language through a trained bridge. |
| Stack | A complete architecture, including learned components, supporting software, control boundaries and alternatives. | ST01 combines retrieval, reranking and generation. |

The 35 family IDs are stable catalogue labels, not mutually exclusive scientific categories or counts of independent models. The six supporting roles, C1–C6, describe routers, validators, adapters, evidence stores, execution gates and evaluation machinery. A supporting component may itself require learning; its implementation determines that.

Two family labels also do not establish a two-model implementation. A pattern may reuse one checkpoint in several roles, require an additional critic or adapter, or use a representation that is optimized rather than pretrained. Read **Extra components**, **Required access** and the full stack before counting models or estimating work.

The prefixes **N** and **E** are editorial record IDs. They do not encode evidence strength or readiness. Read the **Evidence** field. **U01–U10** are the workbook's preconnected custom idea slots.

## The coupling is the explanation

An idea needs more than two plausible model names. Its record specifies what each component can do alone, what crosses their interface, and what the coupling adds. The eight mechanism labels are:

| Mechanism | What to inspect |
| --- | --- |
| Pipeline | The output passed to the next stage, including its format, provenance and errors. |
| Learned interface | The bridge, alignment objective and compatible component representations. |
| Gradient guidance | The score or gradient, the optimized object and the required internal access. |
| Feedback loop | The observation, critique or error signal returned to an earlier stage, plus the stopping rule. |
| Training | How one role supplies examples, rewards, supervision or another learning signal to a different role. |
| Routing | The decision that allocates requests, compute or responsibility between available models. |
| Fusion | How multiple signals or representations are combined and calibrated. |
| Planner-executor | How proposed steps map to supported actions, current feasibility and execution feedback. |

These labels organize the records. They are not a guarantee that arbitrary models within the named families expose the required interface. A hosted API may offer text or images while hiding the hidden states, denoising scores or gradients that a particular coupling needs.

The **Phase** field distinguishes inference, training and designs that use both. A teacher or critic can contribute during training and disappear from the deployed system. The resulting capability may then reside in one model.

## Two independent judgment axes

| Level | Potential against the stated baseline | Feasibility of the intended implementation |
| --- | --- | --- |
| **3** | New capability absent from the isolated components | Standard integration with suitable interfaces |
| **2** | Major improvement to a capability | Custom implementation, adapters or training |
| **1** | Incremental improvement | Research workflow or substantial exploration |
| **0** | No added benefit for this use case | Blocked for the intended implementation |

Potential is relative to the stated components and task. A level 3 idea can have a well-established published precedent or an existing integrated alternative. It does not assert new research. Feasibility describes the work needed for the stated design; it does not certify production readiness.

The workbook does not combine these axes into a weighted score or multiply them into a ranking. **Potential × feasibility** labels a two-dimensional count grid. Each cell counts selected ideas with that pair of judgments. Ideas with zero or an unrated axis are counted separately outside the grid.

Reference judgments remain in **Pattern Data**. In **Workbench**, a blank personal value keeps the reference judgment. An explicit **0** replaces it. Your effective judgments update the relevant views without overwriting the curated reference values.

## Evidence has a defined scope

| Label | What it says | What still needs to be established |
| --- | --- | --- |
| **Demonstrated** | A named precedent implements the core mechanism. | Results for arbitrary component substitutions, the reader's task or the proposed deployment. |
| **Extension** | The composition adapts a demonstrated mechanism. | Whether the specific adaptation works and adds the intended benefit. |
| **Hypothesis** | Ingredients or related work exist. | Whether the proposed coupling and its expected gain work. |

An evidence label applies to the mechanism and scope described in that record. The **Evidence scope** field and the source register explain what each reference supports. A source establishing one component does not establish a complete composition that happens to contain it.

The repository documents external research and design judgments. It does not claim that its author reproduced the cited experiments. The supplied workbook contains no completed local experiment outcomes. References to papers, repositories and model cards are pointers to those sources; no model weights or third-party implementations are included.

**Validated locally** is a separate Workbench state. When the stage is set to **Validated**, the workbook asks for an experiment, a criterion and an observed outcome before showing that state. This checks whether a local record is filled in. It does not judge the quality of the evidence, independently reproduce the test, or upgrade the reference's evidence label.

**Modular**, **Converging** and **Research** describe the design arrangement and development work. They are not forecasts of which architecture will win a market.

## Reading the Pair Map

The Pair Map counts documented patterns under the selected evidence filter. Several records can occupy the same family pair because their mechanisms, phases or intended capabilities differ.

The displayed matrix is symmetric: an off-diagonal record appears in both A/B and B/A cells. These mirrored counts represent the same record. A same-family record appears once on the diagonal. To count records from the matrix, use one triangle plus the diagonal; summing the entire matrix double-counts off-diagonal records.

The map does not describe information-flow direction. Read **Direction**, **Coupling** and the idea card for that. It also does not assign compatibility scores. A blank displayed cell means that no qualifying idea is documented here. It does not rule out an effective design.

Same-family combinations are retained deliberately. N05 combines different protein-design roles within S2. N16 uses language generation, critique and revision within L1. In the latter case, one checkpoint can perform all three roles.

## Designing a useful test

Begin with the capability claim and the decision the result should inform. Identify the task, data, component versions, available interfaces and resource budget before setting the success criterion.

The workbook suggests comparing five kinds of evidence where they apply:

1. **The isolated components or roles.** Establish what each can already do without the proposed coupling.
2. **A simple pipeline.** Check whether an ordinary handoff achieves the task without the additional mechanism.
3. **The proposed coupling.** Evaluate the complete design and include its supporting components.
4. **The best simpler or integrated alternative.** Test whether the added complexity buys enough benefit to matter.
5. **An ablation.** Remove or disrupt the coupling to test whether it contributes to the result.

Use held-out tasks and match the budgets relevant to the claim. These may include training data, real environment interactions, inference calls, tokens, latency or compute. Record the chosen constraint and measured costs; equal numbers of components do not establish equal budgets. When budgets cannot be matched, report the difference rather than attributing all improvement to the coupling.

Define success before observing the result. The workbook's suggested criteria are starting points: turn terms such as “improves” or “unacceptable” into task-specific thresholds before testing. Record failures and regressions as well as average gains. A useful outcome can be that a simpler design wins, a proposed mechanism adds no measurable value, or the required interface is unavailable.

The [worked examples](EXAMPLES.md) show how these comparisons change with the mechanism. N16 needs an equal-budget resampling control; N11 needs a shuffled-graph control. Those controls answer different questions.

## Historical material and revisions

**Legacy** preserves the earlier workbook's scores, narratives and source register for traceability. Its old fit scores are retired and do not drive the current views. They should not be merged with the current potential, feasibility or evidence fields.

When proposing a change, retain stable IDs, state the affected claim and distinguish a source correction from a revised judgment or new local result. The workbook remains the source of truth; the CSV and JSON files make its records easier to inspect, compare and reuse. See [CONTRIBUTING.md](../CONTRIBUTING.md) for the contribution workflow.
