# Four ways a combination can add value

These examples follow four existing workbook records. They explain the proposed mechanism, the scope of the cited precedent and the comparison that could establish value in a new application. The experiments below are **test designs**, not results produced by this project.

The full records are in [patterns.csv](../data/patterns.csv). Reference IDs resolve in [references.csv](../data/references.csv). Read [METHODOLOGY.md](METHODOLOGY.md) for the evidence labels and rating definitions.

## N01 — Create 3D assets from a 2D image prior

| Field | Workbook record |
| --- | --- |
| Families | **G1** image diffusion or flow model + **G4** 3D generation model |
| Mechanism and phase | **Gradient guidance**, during **training** |
| Evidence | **Demonstrated** |
| Reference judgments | Potential **3**; feasibility **1** |
| Precedent | **R001**, [DreamFusion: Text-to-3D using 2D Diffusion](https://arxiv.org/abs/2209.14988) |

### What the coupling creates

The image model supplies a learned prior over plausible images. A differentiable scene representation can render views, but its initial parameters do not encode the requested object. In the workbook's account of DreamFusion, renders from multiple viewpoints receive score-distillation guidance from a frozen text-conditioned diffusion model. That guidance updates the scene representation.

The result is a text-guided process for creating a viewable 3D scene. The G4 role here is an optimized scene representation, not necessarily a second pretrained generator. The coupling requires a differentiable renderer, camera sampling, regularization and access to the diffusion model's score or denoising computation. A normal image-generation endpoint does not by itself supply those interfaces.

### What the precedent establishes

R001 supports the core optimization mechanism. The record does not treat that as evidence of manufacturing validity, reliable engineering dimensions or equivalent behavior with an arbitrary replacement image model.

### A test that could reject the idea

Use a fixed prompt set and a declared resource budget. Compare the full optimization with a version that removes the image-prior guidance, and with a dedicated 3D-generation alternative. Inspect held-out viewpoints and the underlying geometry as well as attractive rendered views.

The workbook's success criterion is prompt-relevant structure that remains consistent across unseen viewpoints and improves on the ablation without unacceptable geometry artifacts. Before testing, specify the required structural checks and acceptable artifact rate for the intended use. A design that produces convincing views while failing those checks has not met that criterion.

**Simpler alternative to consider:** a dedicated text/image-to-3D model, or reconstruction from photographs when the target is an observed object.

## N02 — Give a language model a learned visual interface

| Field | Workbook record |
| --- | --- |
| Families | **V1** vision encoder + **L1** autoregressive subword LLM |
| Mechanism and phase | **Learned interface**, involving **training and inference** |
| Evidence | **Demonstrated** |
| Reference judgments | Potential **3**; feasibility **2** |
| Precedent | **R002**, [BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models](https://proceedings.mlr.press/v202/li23q.html) |

### What the coupling creates

An image encoder supplies visual features. A text-only language model generates linguistic responses but cannot directly inspect the image evidence. The workbook uses BLIP-2 as a precedent for training a querying transformer, or Q-Former, to bridge those roles while the large component models remain frozen.

The new capability comes from the learned relationship between visual features and the language model's representation. Matching vector dimensions or passing arbitrary image embeddings to a text API would not establish that relationship. The design needs compatible internal access, image/text supervision, preprocessing and an evaluation task that actually depends on the image.

### What the precedent establishes

R002 supports the frozen-encoder/frozen-language-model bridge. Its inclusion does not establish performance on specialist diagrams, tiny text, a new pair of backbones or the reader's own image collection. An existing vision-language model remains a relevant alternative.

### A test that could reject the idea

Compare the trained bridge with a random or frozen bridge and with a caption-then-language-model pipeline. Use held-out questions whose answers require visual details, including cases that language priors alone cannot resolve. Declare the training and inference resources available to each design and record any material differences.

The workbook's criterion is improved grounded answer accuracy over both controls. Set the required margin and evaluation procedure before the experiment. If the caption pipeline performs as well within the task's constraints, the proposed learned bridge may not justify its additional training work.

**Trust boundary:** text visible inside an image remains input content. The visual interface should not give that text authority to change system instructions or invoke tools.

## N16 — Improve an answer through a separate critique step

| Field | Workbook record |
| --- | --- |
| Families | **L1 + L1** |
| Mechanism and phase | **Feedback loop**, during **inference** |
| Evidence | **Demonstrated** |
| Reference judgments | Potential **2**; feasibility **3** |
| Precedent | **R016**, [Self-Refine: Iterative Refinement with Self-Feedback](https://arxiv.org/abs/2303.17651) |

### What the coupling creates

A generator produces a draft. A critic identifies candidate defects against a declared rubric. A revision step uses that feedback, subject to a stopping rule. The workbook records Self-Refine as a precedent using one model in these different roles. Separate checkpoints are optional.

The proposed gain is a better final answer through targeted revision. Feedback is still an output to evaluate: it does not establish that the objection is correct, and agreement between roles does not provide independent verification.

### What the precedent establishes

R016 reports improvements on selected tasks. The workbook does not infer guaranteed factual correctness, gains on every task, or additional benefit from introducing a second checkpoint. This is a same-family pattern and can also be a same-checkpoint workflow.

### A test that could reject the idea

Compare the first draft, critique-guided revision and **equal-budget fresh resampling**. Predefine the budget, such as total inference tokens or calls, and evaluate final outputs blind against criteria independent of the critique used to produce them. Include cases in which the first answer was already correct.

The workbook's criterion is better final quality than equal-budget resampling while rarely damaging already-correct answers. Before testing, specify the minimum gain and maximum acceptable regression rate. Improvement over the first draft alone leaves open whether the feedback mechanism helped or whether additional generation effort would have achieved the same result.

**Simpler alternatives to consider:** one stronger generation call, deterministic validation, or independent human review. Critique must not grant new tool permissions or be presented as verified evidence.

## N11 — Forecast stress through an operational dependency graph

| Field | Workbook record |
| --- | --- |
| Families | **T3** time-series foundation model + **S1** graph or equivariant scientific model |
| Mechanism and phase | **Fusion**, involving **training and inference** |
| Evidence | **Hypothesis** |
| Reference judgments | Potential **3**; feasibility **1** |
| Partial precedents | **R011**, [Graph WaveNet for Deep Spatial-Temporal Graph Modeling](https://arxiv.org/abs/1906.00121); **R021**, [A decoder-only foundation model for time-series forecasting](https://arxiv.org/abs/2310.10688) |

### What the coupling proposes

A temporal model forecasts local signals. A graph model represents relationships between services or assets. The proposal feeds aligned forecasts and their uncertainty into a trained model of typed dependencies, with the aim of anticipating useful downstream warning signals.

This design requires stable node identities, meaningful edges, synchronized histories and outcome labels. Evaluation must exclude future topology and incident information. Forecast uncertainty needs to remain visible across the interface.

### What is established, and what remains open

The workbook cites Graph WaveNet as a precedent for joint graph/temporal prediction and TimesFM as a precedent for pretrained temporal forecasting. Those sources do not demonstrate this particular modular combination for operational dependencies. The coupling and its expected gain are the hypothesis.

Potential 3 therefore expresses the intended capability relative to the isolated roles. It is not an empirical result or a confidence score.

### A test that could reject the idea

Compare temporal-only, graph-only and fused models using incidents held out by time and entity. Add a fused model whose graph edges are shuffled. Use a declared, comparable evaluation budget and compare warning lead time at a **matched false-alert burden**.

The workbook's criterion is that the true graph improves useful lead time beyond the component baselines and the shuffled-edge control. Predefine the required lead-time gain and acceptable false-alert burden. If shuffled edges perform equally well, the result does not support the claim that the intended dependency structure adds value.

**Simpler alternatives to consider:** a single spatiotemporal graph model, conventional threshold alarms or an explicit engineering dependency simulator. Predictive relationships alone do not establish causal transmission. Any operational action needs separately authorized and validated decision logic.

## Recording the result

For any of these examples, use **Workbench** to record your task-specific experiment, criterion, observed outcome and evidence link. Keep the original pattern ID so the result remains traceable. A failed test, a blocked interface or a better simpler alternative is useful evidence for the next design decision.
