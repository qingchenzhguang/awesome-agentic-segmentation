<h1 align="center">Awesome Agentic Segmentation</h1>

<p align="center">
  <a href="#browse"><img src="https://img.shields.io/badge/entries-33-087e78?labelColor=0c2030" alt="33 entries"></a>
  <a href="#design-space"><img src="https://img.shields.io/badge/domains-5-087e78?labelColor=0c2030" alt="5 imaging domains"></a>
</p>

<p align="center">
  <a href="#start-here"><strong>Start here</strong></a> ·
  <a href="#browse">Browse</a> ·
  <a href="README.zh-CN.md">中文</a> ·
  <a href="https://qingchenzhguang.github.io/awesome-agentic-segmentation/">Website</a>
</p>

![An orange butterfly, a teal mask missing its lower right wing, and a corrected mask covering all four wings](assets/hero.svg)

<p align="center"><em>In this illustration, the agent adds a point on the missing wing and requests a new mask.</em></p>

## Start here

| Task | Where to start |
| :--- | :--- |
| **Watch a mask change** | Download a `trace.html` from the [VASA examples](https://github.com/Wayne2Wang/VASA/tree/main/outputs) and open it locally to replay tool calls and mask edits. |
| **Segment by text** | Follow the [SAM 3 Agent notebook](https://github.com/facebookresearch/sam3/blob/main/examples/sam3_agent.ipynb) for a single image, or use [VASA](https://github.com/Wayne2Wang/VASA) to edit one mask across turns. Both need model weights and a VLM endpoint. |
| **Connect a coding agent** | [SAM 3 Segmentation Skill](https://github.com/lillyguisnet/sam3-segmentation) provides a CLI for 2D review. [nnInteractive Agent](https://github.com/MIC-DKFZ/nninteractive-agent) exposes 3D tools over MCP. |
| **Annotate 3D scans** | See the [nnInteractive demo setup](https://github.com/MIC-DKFZ/nninteractive-agent#web-demo) or inspect MRI experiment traces in [agentic-segmentation](https://github.com/sameed-khan/agentic-segmentation). |
| **Choose a medical model or prompt** | [MedSegAgent](https://github.com/uni-medical/MedSegAgent) selects a model and label. [MedSAM-Agent](https://github.com/CUHK-AIM-Group/MedSAM-Agent) chooses points, boxes or when to stop. |
| **Segment microscopy images** | [GenCellAgent](https://github.com/yuxi120407/GenCELLAgent) selects a segmenter. [ask-to-mask](https://github.com/janelia-cellmap/ask-to-mask) uses a vision-language critic to guide revisions. |
| **Map farmland** | [FarmSeeker](https://github.com/WithoutOcean/FarmSeeker) retrieves imagery from other dates to resolve ambiguous regions. |
| **Evaluate a workflow** | Study presets and traces in [agentic-segmentation](https://github.com/sameed-khan/agentic-segmentation). [BIABench](https://github.com/BIABench/BIABench) scores both the process and the result on 16 bioimage tasks. |

## Browse

| Role | What to look for | Entries |
| :--- | :--- | ---: |
| [Agents & Applications](#agents--applications) | Who chooses a tool, edits the mask or stops? | 13 |
| [Harnesses & Frameworks](#harnesses--frameworks) | How are runs controlled and recorded? | 2 |
| [Tools & Integrations](#tools--integrations) | What can an agent call or inspect? | 10 |
| [Evaluation & Benchmarks](#evaluation--benchmarks) | What gets scored? One independent benchmark and five within projects. | 1 + 5 |
| [Examples & Tutorials](#examples--tutorials) | Where can I see a run or follow a notebook? | 3 |
| [Papers & Surveys](#papers--surveys) | Which research explores agent decisions and feedback? | 4 |
| [Related Resources](#related-resources) | Model backends and adjacent work outside the 33 entries | 9 |

[Overview](#overview) · [Design space](#design-space) · [Patterns](#patterns) · [Maintenance](#maintenance) · [Open questions](#open-questions) · [Contributing](#contributing) · [Usage](#usage-notice)

## Overview

**What does the agent do after it sees the mask?** In a feedback loop, it calls a segmentation tool, inspects the result and decides whether to change the prompt, edit the mask or stop.

This guide also covers systems that make decisions earlier, such as choosing a model, and the tools, harnesses and benchmarks that support them. The entries distinguish those roles. Standalone models are in [Related Resources](#related-resources).

## Design space

The section gives each entry its **role**. Read the **Scope** column from left to right for domain, prompt and dimensionality.

| Dimension | Options |
| :--- | :--- |
| **Role** | Agent & application · Harness · Tool / integration · Benchmark · Example · Paper |
| **Domain** | Natural images · Medical · Remote sensing · Microscopy · Video |
| **Prompt** | Text · Points · Boxes · Masks · Interactive · No prompt |
| **Dimensionality** | 2D · 3D · Video |

## Patterns

- **Where the decision happens.** MedSegAgent selects a model before segmentation. MedSAM-Agent chooses the next prompt or stops. LORE uses the current mask and error residuals to request a correction.
- **What the agent sees.** nnInteractive Agent exposes 3D renders. ComfyUI Segmentation Agent shows numbered candidates. In ask-to-mask, a vision-language model critiques the generated mask.
- **What gets measured.** MedSegAgent measures model selection, SegAgent evaluates mask overlap, and BIABench scores both the workflow and its result. See [evaluation protocols](#evaluation--benchmarks).
- **Coverage.** Medical imaging accounts for six of the 13 agent entries and three of the ten tools. Industrial inspection remains an [open question](#open-questions).

## Agents & Applications

These systems make decisions at different stages, from routing an initial request to correcting a mask.

| Project | What it provides | Scope |
| :--- | :--- | :--- |
| **[VASA](https://github.com/Wayne2Wang/VASA)** · [paper](https://arxiv.org/abs/2605.19410) | A vision-language model (VLM) inspects a working mask and calls SAM 3 to revise it. Each run records the tool calls for replay. | `Natural images` · `Text` · `2D` |
| **[MedSAM-Agent](https://github.com/CUHK-AIM-Group/MedSAM-Agent)** · [paper](https://arxiv.org/abs/2602.03320) | Qwen3-VL chooses positive or negative points, a box or an early stop. Includes inference scripts and a multi-turn RL recipe. | `Medical` · `Points` `Boxes` · `2D` |
| **[MedSegAgent](https://github.com/uni-medical/MedSegAgent)** | Routes text requests to an nnU-Net model and label IDs. The TotalSegAgent branch runs CT/MR segmentation and displays the result. | `Medical` · `Text` · `3D` |
| **[SegAgent](https://github.com/aim-uofa/SegAgent)** · [paper](https://arxiv.org/abs/2503.08625) | Imitates human annotators to refine a mask over several interactions. Includes weights, inference code and HLMAT trajectories. | `Natural images` · `Text` `Interactive` · `2D` |
| **[VoxelSage](https://github.com/ZJUMAI/VoxelSage)** · [paper](https://arxiv.org/abs/2609.37648) | A language agent calls VISTA3D or TotalSegmentator for abdominal CT, then supports measurement, key-slice selection and 3D reconstruction. | `Medical` · `Text` `Interactive` · `3D` |
| **[GenCellAgent](https://github.com/yuxi120407/GenCELLAgent)** | Routes microscopy images to one of six segmenters. A VLM scores the result, and the system retains configurations and accepts human corrections. | `Microscopy` · `Text` `Interactive` · `2D` |
| **[ask-to-mask](https://github.com/janelia-cellmap/ask-to-mask)** | A VLM writes the prompt and a critic reviews the mask to guide the next iteration. For 3D, SAM 3 predictions from orthogonal planes vote on the mask. | `Microscopy` · `Text` `Points` · `2D` `3D` |
| **[FarmSeeker](https://github.com/WithoutOcean/FarmSeeker)** | When farmland regions are ambiguous, the agent retrieves more imagery, reasons across dates and refines the mask with SAM 2.1. | `Remote sensing` · `Text` `Masks` · `2D` |
| **[Refer-Agent](https://github.com/iSEE-Laboratory/Refer-Agent)** · [paper](https://arxiv.org/abs/2602.03595) | Agents check the target description before SAM 2 propagates the mask through the video. | `Video` · `Text` · `Video` |
| **[Agentic-SAM](https://github.com/mdialameh/Agentic-SAM)** | Uses LangGraph to coordinate SAM 3, Medical-SAM3 and MedSAM2 for box-prompted PTMC segmentation, RFA video tracking and live notes. | `Medical` · `Text` `Boxes` · `2D` |
| **[MMedAgent](https://github.com/Wangyixinxin/MMedAgent)** · [paper](https://aclanthology.org/2024.findings-emnlp.510/) | Selects specialist tools for medical images. For segmentation it calls MedSAM for boxes or Grounding DINO with MedSAM for text. | `Medical` · `Text` `Boxes` · `2D` |
| **[Change-Agent](https://github.com/Chen-Yang-Liu/Change-Agent)** · [paper](https://ieeexplore.ieee.org/document/10591792) | Routes questions about two dates to a change model. It returns masks and descriptions and answers follow-ups without revising the masks. | `Remote sensing` · `Text` · `2D` |
| **[LORE](https://github.com/nourhanb/LORE-Interactive-Agentic-Segmentation-Framework-)** | Uses the current mask, residual errors and shape to request a click, box or scribble, or to stop. Only the agent code is released. | `Medical` · `Interactive` · `3D` |

[↑ Back to browse](#browse)

## Harnesses & Frameworks

Reusable execution machinery: planning, code generation and tests, presets, traces, budgets, retries and evaluation splits. A general framework is listed only when the repository shows a concrete segmentation integration.

| Project | What it provides | Scope |
| :--- | :--- | :--- |
| **[VisionAgent](https://github.com/landing-ai/vision-agent)** | Plans a vision task, generates Python that calls tools including SAM 2 instance segmentation and video tracking, tests the code and iterates; the repository description marks it deprecated. | `Natural images` · `Text` · `2D` |
| **[agentic-segmentation](https://github.com/sameed-khan/agentic-segmentation)** | A general coding agent drives nnInteractive through `seg_*` tools for 3D MRI tumours; versioned presets, per-run traces, evaluation splits and an experiment log. | `Medical` · `Interactive` · `3D` |

**Notes.** `VisionAgent` is documented and its tool inventory is real, but new work should not start from a deprecated repository. `agentic-segmentation` uses `integrate` as its default branch and DVC for heavy artifacts, and frames itself as an investigation rather than a product.

[↑ Back to browse](#browse)

## Tools & Integrations

Backends, MCP servers, skills, plugins and fixed pipelines an agent can call. The host (who calls) and the backend (who computes) are the point of this section; a wrapper is not an agent.

| Project | What it provides | Scope |
| :--- | :--- | :--- |
| **[SAM 3](https://github.com/facebookresearch/sam3)** | Meta's promptable concept model, with a bundled agent package in which an MLLM calls `segment_phrase`, `examine_each_mask`, `select_masks` and `report_no_mask`. | `Natural images` · `Text` `Points` `Boxes` · `2D` |
| **[nnInteractive Agent](https://github.com/MIC-DKFZ/nninteractive-agent)** · [paper](https://arxiv.org/abs/2610.31080) | MCP server plus agent skill: the host agent prompts nnInteractive with scribbles, boxes and points, inspects 3D renders, undoes and corrects. | `Medical` `Microscopy` · `Interactive` · `3D` |
| **[SAM 3 Segmentation Skill](https://github.com/lillyguisnet/sam3-segmentation)** | Skill wrapping SAM 3 in staged CLI commands — find, click, everything, then audit, select, review-sheets, refine and export — with reversible review decisions. | `Natural images` · `Text` `Points` `Boxes` · `2D` |
| **[ComfyUI Segmentation Agent](https://github.com/adambarbato/ComfyUI-Segmentation-Agent)** | ComfyUI node where a vision LLM splits a character description into SAM 3 phrases, inspects numbered mask candidates and accepts a subset. | `Natural images` · `Text` · `2D` |
| **[Grounded SAM 2](https://github.com/IDEA-Research/Grounded-SAM-2)** | Fixed Grounding DINO or Florence-2 → SAM 2 pipelines for open-vocabulary masks and video tracking; a backend, with no feedback loop. | `Natural images` `Video` · `Text` · `2D` `Video` |
| **[proofreader-mcp](https://github.com/janelia-cellmap/proofreader-mcp)** | MCP server that ranks likely overmerge, oversegment, junk or misclassified objects for the host LLM and records human verdicts; it runs no model. | `Microscopy` · `No prompt` · `3D` |
| **[gfm-mcp](https://github.com/yuyi1008688/gfm-mcp)** | MCP tools for geospatial foundation models: building and water segmentation, object and change detection, zero-shot classification and embeddings, on CPU. | `Remote sensing` · `Text` · `2D` |
| **[MCP-Slicer](https://github.com/zhaoyouj/mcp-slicer)** | MCP server driving 3D Slicer: list MRML nodes, run Python in Slicer and capture slice and 3D screenshots to close a ReAct loop. | `Medical` · `No prompt` · `3D` |
| **[BioImage-Agent](https://github.com/llnl/bioimage-agent)** | napari plugin exposing the viewer over MCP so external agents can inspect images and call napari's public API from another process. | `Microscopy` · `No prompt` · `2D` |
| **[MedMCP](https://github.com/medmcp/medmcp)** | On-premise agentic workspace: a locally served model plans, installable tool stacks compute and a viewer shows segmentation overlays; data stays local by default. | `Medical` · `Text` · `3D` |

**Notes.** `SAM 3` weights need Hugging Face terms acceptance, and the repository uses a custom Meta licence. `SAM 3 Segmentation Skill` was largely written by an AI, by the author's own statement, and `ComfyUI Segmentation Agent` ships a test file that imports a class the repository does not define. `gfm-mcp` is GPL-3.0, and `MedMCP` states it is not licensed for clinical use.

[↑ Back to browse](#browse)

## Evaluation & Benchmarks

What is measured matters: a script that runs, a model judging its own mask and accuracy against human annotation are three different things.

| Benchmark | What it measures | Scope |
| :--- | :--- | :--- |
| **[BIABench](https://github.com/BIABench/BIABench)** · [paper](https://arxiv.org/abs/2609.34274) | 16 real bioimage-analysis tasks reconstructed from published studies, scored on both the produced result and the analysis process, behind one `run(instruction, input_dir, output_dir)` interface. | `Microscopy` · `Text` · `2D` |

**Benchmarks released inside listed projects** are cross-linked rather than duplicated as entries, because a project keeps one canonical row in this list.

| Benchmark | Hosted in | What it measures |
| :--- | :--- | :--- |
| [nnInteractive Agent benchmark](https://github.com/MIC-DKFZ/nninteractive-agent/blob/master/benchmark/README.md) | nnInteractive Agent | Mean Dice of Claude Code and Codex driving nnInteractive on 14 public CT, MRI, PET and micro-CT images and 51 targets. |
| [HLMAT evaluation](https://github.com/aim-uofa/SegAgent/blob/main/evaltools/eval.md) | SegAgent | Mask quality after human-like click trajectories, scored with the repository's IoU script. |
| [MSTT-199 and BEAMSTER splits](https://github.com/sameed-khan/agentic-segmentation/tree/integrate/eval) | agentic-segmentation | Coding-agent segmentation of soft-tissue tumours and brain metastases in 3D MRI, with per-run scores and trajectories. |
| [GSFS-Bench](https://github.com/WithoutOcean/FarmSeeker) | FarmSeeker | Farmland segmentation with reasoning-and-querying; dataset not yet released. |
| [MedSegAgent model-selection test set](https://github.com/uni-medical/MedSegAgent/blob/main/evaluate.py) | MedSegAgent | Dataset-level hit rate of the routing pipeline, not mask Dice. |

[↑ Back to browse](#browse)

## Examples & Tutorials

Runnable walkthroughs. Each belongs to a project already listed above; it is a way in, not a separate project.

| Example | What you get | Source and scope |
| :--- | :--- | :--- |
| **[SAM 3 Agent notebook](https://github.com/facebookresearch/sam3/blob/main/examples/sam3_agent.ipynb)** | Official notebook: builds SAM 3, calls a vLLM-served Qwen3-VL, runs `run_single_image_inference` and saves the prediction, mask and agent history. | SAM 3 · `Natural images` · `Text` · `2D` |
| **[VASA demo and trace viewer](https://github.com/Wayne2Wang/VASA/tree/main/outputs)** | Three recorded queries; opening `trace.html` replays planning, tool calls and mask edits without running anything. | VASA · `Natural images` · `Text` · `2D` |
| **[nnInteractive Agent web demo](https://github.com/MIC-DKFZ/nninteractive-agent#web-demo)** | Browser chat over the same MCP tools and skill, with live 2D/3D views for people without an agent installed. | nnInteractive Agent · `Medical` · `Interactive` · `3D` |

[↑ Back to browse](#browse)

## Papers & Surveys

Research that directly informs segmentation agents. Where a project already has a row above, its paper is linked from that row instead of appearing here again.

| Work | What it contributes | Scope |
| :--- | :--- | :--- |
| **[RSAgent](https://arxiv.org/abs/2512.24023)** | Agentic MLLM that queries a segmentation toolbox, observes visual feedback and revises its spatial hypothesis over multiple turns; no public code repository was found. | `Natural images` · `Text` · `2D` |
| **[RSure-Agent](https://github.com/AIRS101/RSure-Agent)** · [paper](https://arxiv.org/abs/2610.04836) | Remote-sensing agent that verifies tool observations before reusing them; the core tool-calling and verification code is still listed as unreleased. | `Remote sensing` · `Text` · `2D` |
| **[VoxelPrompt](https://arxiv.org/abs/2410.08397)** | Vision-language agent that emits executable instructions to a frozen segmentation network for 3D medical images; no public code repository was found. | `Medical` · `Text` · `3D` |
| **[SEER](https://github.com/Ztrura/SEER)** · [paper](https://arxiv.org/abs/2603.08215) | Reasoning model that grounds clinical language and emits an executable target specification for a segmentation backbone; checkpoints, inference code and an evaluation split are released. | `Medical` · `Text` · `3D` |

[↑ Back to browse](#browse)

## Related Resources

Useful, but outside the curation boundary: model layers, adjacent agent directions, and benchmarks that do not score segmentation.

| Resource | Why it is linked |
| :--- | :--- |
| [awesome-semantic-segmentation](https://github.com/mrgloom/awesome-semantic-segmentation) | Classic segmentation model, dataset and tool index — the model layer this list does not catalogue. |
| [Awesome-Segment-Anything](https://github.com/liliu-avril/Awesome-Segment-Anything) | Promptable segmentation papers, including SAM-family and interactive segmentation work. |
| [awesome-medical-imaging-agents](https://github.com/Nanboy-Ronan/awesome-medical-imaging-agents) | Broad medical-imaging agent index with a segmentation-and-annotation section. |
| [Awesome-Multimodal-Agent](https://github.com/OpenEnvision/Awesome-Multimodal-Agent) | Multimodal agent papers adjacent to tool-using segmentation agents. |
| [SAM 2](https://github.com/facebookresearch/sam2) | Promptable image and video segmentation backend used by several systems above. |
| [nnInteractive](https://github.com/MIC-DKFZ/nnInteractive) | 3D interactive segmentation framework behind the nnInteractive Agent entry. |
| [MedSAM2](https://github.com/bowang-lab/MedSAM2) | Medical promptable segmentation and tracking model used as a backend by medical agents here. |
| [Seg-Zero](https://github.com/JIA-Lab-research/Seg-Zero) | Reasoning-chain segmentation with a separate mask decoder; no tool loop, so it is linked rather than curated as an agent. |
| [ThinkGeo](https://github.com/mbzuai-oryx/ThinkGeo) | Tool-augmented remote-sensing agent benchmark; not segmentation-scored. |

[↑ Back to browse](#browse)

## Maintenance

The list is kept by reading, not by running. For each candidate:

1. **Discovery.** Search GitHub and the awesome lists linked above, then follow paper and project links to their repositories and demos.
2. **Evidence.** Read the project's own README and, where the entry claims a loop, the source files that implement it — tool definitions, the agent step, the feedback handling, the evaluation script. Nothing is cloned, installed or executed.
3. **Record.** Write the entry, then store the full description, tags, status, verification date and evidence URLs in [data/resources.json](data/resources.json).

Status (`Active`, `Early`, `Paper only`, …) and the last-checked date live in that JSON record rather than in every table row, so the tables stay readable; entries that are deprecated or paper-only say so in their description. Re-checks update the date for the rows actually re-read, and changes are logged in [docs/research-notes.md](docs/research-notes.md). The current snapshot was last checked on **2026-11-05**.

The [website](https://qingchenzhguang.github.io/awesome-agentic-segmentation/) is generated from the same JSON by `python scripts/build_site.py`, so a data change ships by rebuilding `index.html`.

## Open questions

- **Independent evaluation.** BIABench is the only independent benchmark here; most evidence for the agent systems is author-run.
- **Industrial inspection.** No agentic segmentation system with an inspectable tool loop was verified for this domain, so the section is intentionally absent rather than filled.
- **Licences.** Not verified uniformly. Some repositories have a README that conflicts with their metadata, and some have no root licence file at all.
- **Runtime verification.** Nothing here was installed or run, so no row claims "works"; a passing script is not the same as a good mask.
- **Tool and skill evaluation.** The MCP servers and agent skills have little third-party evaluation; their evidence is what the authors report.

## Contributing

The list is public and the contribution process is not open yet. Inclusion criteria, category rules, the table format, source requirements and the maintenance process are in [CONTRIBUTING.md](CONTRIBUTING.md); maintenance agents should read [AGENTS.md](AGENTS.md) first. In short: a row needs a canonical link, a role, one factual summary and tags, with the evidence recorded in [data/resources.json](data/resources.json), and unknown things stay `unknown`.

## Usage notice

**No licence has been chosen for this list.** The list is public to read, but no right to reuse or redistribute the compilation is granted until a licence is chosen. Every linked project keeps its own licence, which the reader must check before use. No third-party README, image, dataset or code is copied here, and no weights or datasets are included.

Nothing here is medical, safety or security advice, and no entry has been clinically evaluated.

---

**33 entries** · **5 embedded benchmarks** · **9 related resources** · machine-readable records in [data/resources.json](data/resources.json) · selection notes and rejected candidates in [docs/research-notes.md](docs/research-notes.md)
