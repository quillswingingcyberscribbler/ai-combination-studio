# Using AI Combination Studio

Start with a capability you would like to create or improve. The workbook helps you identify a plausible combination, understand its mechanism and decide what evidence would justify implementing it.

The main file is [`workbook/AI_Combination_Studio.xlsx`](../workbook/AI_Combination_Studio.xlsx). Microsoft Excel is the primary experience. The workbook contains formulas, dropdowns, internal links and a chart, and has no VBA macros. It does not call AI services.

## A first session: investigate a learned visual interface

1. Open **Discover**. Leave the filters at **Any** and the page at **1**.
2. Click **N02**, “Give a language model a learned visual interface.” The link opens its **Idea Lab** card.
3. Read the two component descriptions. Then read **What the combination adds** and **Coupling mechanism**. The proposed value depends on a trained bridge between representations.
4. Read **Access and training needed**. This distinguishes a learned interface from simply passing an image description to a text model.
5. Read **What the evidence establishes** and the **Simpler or integrated alternative**. A published mechanism is a starting point for choosing your own implementation.
6. Follow **Assess / plan experiment** to **Workbench**. Adapt the experiment and criterion to your task. Include questions whose answers require actual image detail, and compare against the caption-then-language-model alternative.
7. Enter ratings only after deciding what baseline and implementation you mean. Record results when the test has been run.

The [worked examples](EXAMPLES.md) explain this and three other cases in more detail.

## Discover: find a useful starting point

The amber cells at the top are the controls. They filter the idea list and its summary views.

| Control | Cell | Use |
| --- | --- | --- |
| Starting family | B6 | Choose one model family, or **Any** |
| Second family | G6 | Narrow to a second endpoint, or leave **Any** |
| Evidence | L6 | Choose **Demonstrated**, **Extension**, **Hypothesis**, or **Any** |
| Coupling mechanism | B9 | Select a mechanism such as **Learned interface** or **Feedback loop** |
| Search | G9 | Enter a term from an idea's title, capability, phase or domain |
| Page | O9 | Move between result pages; each page displays up to 12 ideas |

Both family endpoints are considered. A family can occur as the first or second component. More than one idea can describe the same pair.

If a result list looks empty, return **Page** to **1**, clear the search text and widen the filters. The workbook has five prepared result pages to accommodate the 42 reference ideas and ten custom slots.

The **Potential × feasibility** grid counts the selected ideas using their current Workbench judgments. It is a cross-tabulation, not a multiplication of the scores. An explicit zero or an unrated axis places the idea outside the 1–3 grid; the workbook reports that count separately.

The evidence chart summarizes reference evidence labels for the selected ideas. A personal rating change does not change the cited evidence classification.

![Discover controls and current results.](images/discover.png)

## Idea Lab: inspect the mechanism

Click an ID in Discover, or use **B6** on Idea Lab and then **Open selected idea** at **M6**.

Each card provides:

- The two model-family roles and what they provide independently.
- The capability or improvement expected from their combination.
- The coupling mechanism and whether it operates during training, inference or both.
- Required access, training, adapters and supporting infrastructure.
- The scope of the cited evidence and the simpler or integrated alternative.
- A proposed experiment, success criterion, trust boundary and failure mode.
- Current potential and feasibility judgments, review state, and links to sources and Workbench.

Read the access requirements before selecting products. A mechanism that needs gradients, internal representations or trainable components may not be available through a hosted inference interface.

![Full N01 card, including mechanism, evidence scope, alternatives and proposed experiment.](images/idea-card.png)

## Pair Map: inspect the collection's coverage

**B6** selects an evidence filter. **F6** highlights a family. The rows and columns cover the 35 family IDs.

A cell reports the number of documented ideas for that family pair. Blank cells display zero records. They are places the collection has not documented under the selected filter; they do not establish technical impossibility or research novelty.

The matrix is symmetric. An idea involving different families appears in both mirrored positions. A same-family idea appears on the diagonal. Do not sum the whole grid to count unique ideas.

The map helps you ask questions such as “Which mechanisms have we documented around this family?” and “Where should we look for an additional example?” Open **Discover** to inspect the cards for a chosen pair.

## Stack Studio: compare complete architectures

Choose one of the ten architecture links at the top. Each stack shows the model stages, the capability of the whole system, additional software and controls, a simpler design, a minimum test and evidence scope.

Count actual learned models or checkpoints separately from role labels. One model may provide more than one role, and some supporting steps may be ordinary software. A chain also does not require every component to connect directly to every other component.

For **ST01**, the knowledge-assistant example distinguishes hybrid retrieval, reranking and generation, then asks whether the extra stages improve evidence use over simpler alternatives.

![ST01 stack with stages, component counts, simpler alternatives and evaluation requirements.](images/stack-studio.png)

## Workbench: make and record your own judgment

Find the row with the same stable idea ID. Amber cells are intended for your input. The reference values remain separately visible.

| Columns | Meaning | What to do |
| --- | --- | --- |
| A–D | ID, title and base ratings | Read the reference values |
| E–F | Your potential and feasibility | Enter 0–3, or leave blank to retain the reference value |
| G–H | Current potential and feasibility | Read the effective values used by the views |
| I | Your stage | Record the current stage of your investigation |
| J–K | Your experiment and criterion | Adapt the prefilled proposal to your setting |
| L | Observed outcome | Record what the experiment actually found |
| M–O | Decision, notes and review date | Record the resulting judgment and context |
| P | Review state | Read the calculated state |
| Q | Your evidence link | Link to a report, result or other supporting evidence |

**Blank and zero have different meanings.** Blank E/F cells retain the reference rating. Zero is an explicit judgment: no added benefit for potential, or blocked implementation for feasibility.

The workbook reports **Validated locally** when the stage is **Validated** and the experiment, criterion and outcome fields are populated. This checks that fields are present. It cannot assess the experiment's quality or truth. Local validation also leaves the reference **Demonstrated / Extension / Hypothesis** label unchanged.

The release copy contains no personal rating overrides, stages, outcomes, decisions, notes, review dates or evidence links. The experiment and criterion fields are prefilled reference suggestions.

## Add an idea using U01–U10

The ten amber rows at the bottom of **Pattern Data** are reserved for your ideas. Their IDs, linked cards and Workbench rows already exist.

1. Choose an empty U-record and keep its ID unchanged.
2. Fill in the title, both family IDs, the capability, the mechanism category and the coupling explanation. Use IDs from **Model Atlas**.
3. Explain required access, additional components, a simpler alternative, evidence scope and a failure mode.
4. Enter a proposed experiment and success criterion. Assign the evidence label that the sources actually support.
5. In the corresponding Workbench row, copy or adapt the proposed experiment into **J** and the success criterion into **K**. These cells are blank for U-records and do not automatically inherit the text from Pattern Data. Add your judgments and results there, then return to Discover and the Pair Map.

A U-record missing any of the six fields in step 2 does not enter the discovery counts. Other incomplete supporting fields do not prevent it from appearing. Complete the evidence, access and evaluation detail before treating it as a developed proposal. If the record does not appear, check those six fields and your current filters.

Adding more than ten custom records is a workbook-development task. Several ranges and card layouts are fixed. Simply inserting a new table row does not create all of the necessary linked views. For a project contribution, the [new-pattern issue form](../.github/ISSUE_TEMPLATE/new_pattern.yml) captures the information the maintainer needs.

## Find the supporting detail

| Sheet | What it provides |
| --- | --- |
| Model Atlas | Family definitions, interfaces, internals, access and maturity; separate supporting roles |
| Pattern Data | The reference records behind the cards and ten custom slots |
| Sources | Source IDs, links, supported claims and limits |
| Legacy | Retired scores, narratives and old references kept for traceability |
| Read Me | The workbook's built-in operating guide and rating definitions |

The sheets are visually distinguished, not password-protected. Keep personal assessments in Workbench. Edit reference rows only when making an intentional project revision.

## Common questions

### Does a high potential rating identify a new scientific discovery?

No. It describes added capability relative to the stated components and use-case baseline. Research novelty needs a separate literature investigation.

### Does Demonstrated mean the author reproduced the result?

It means the source register identifies a precedent implementing the core mechanism. The workbook does not contain a new reproduction of every paper. Read the card's evidence scope before transferring the label to another model or application.

### Why is a new card missing from Discover?

Check the required U-record fields, restore **Page 1**, and clear restrictive filters. If Excel is set to manual calculation, recalculate the workbook. The repository's Python scripts read saved values and cannot update Excel formulas.

### Can I use Google Sheets or LibreOffice?

You can try a copy, but this package does not verify identical behavior in those applications. Check dropdowns, structured references, internal links and recalculation before relying on imported results. The CSV and JSON files provide another way to read the reference content without Excel.

### Should I publish my filled-in Workbench?

Keep the public reference copy separate from your working copy. Your experiments, notes and linked evidence may describe your own projects. The exported reference datasets omit Workbench assessments, but the XLSX itself retains anything you enter there.

### How do I update the GitHub data after editing the reference workbook?

Recalculate and save the workbook in Excel, replace the intended reference copy, and follow [the contribution workflow](../CONTRIBUTING.md). The export tool reads the saved workbook. It does not write back from CSV/JSON or merge spreadsheet edits.
