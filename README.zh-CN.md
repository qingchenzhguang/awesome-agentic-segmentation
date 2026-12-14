<h1 align="center">Awesome Agentic Segmentation</h1>

<p align="center">
  <a href="#browse"><img src="https://img.shields.io/badge/%E6%9D%A1%E7%9B%AE-33-087e78?labelColor=0c2030" alt="33 条"></a>
  <a href="#design-space"><img src="https://img.shields.io/badge/%E9%A2%86%E5%9F%9F-5-087e78?labelColor=0c2030" alt="5 个影像领域"></a>
</p>

<p align="center">
  <a href="#start-here"><strong>按任务查找</strong></a> ·
  <a href="#browse">分类浏览</a> ·
  <a href="README.md">English</a> ·
  <a href="https://qingchenzhguang.github.io/awesome-agentic-segmentation/">网页版</a>
</p>

![从左到右为橙色蝴蝶、漏掉右下翅膀的青绿色掩码，以及覆盖四片翅膀的修正结果](assets/hero.svg)

<p align="center"><em>示意图中，Agent 在漏分的翅膀上补一个前景点，再次调用分割工具。</em></p>

<a name="start-here"></a>

## 按任务查找

| 想做什么 | 从哪里开始 |
| :--- | :--- |
| **回看掩码如何变化** | 从 [VASA 示例](https://github.com/Wayne2Wang/VASA/tree/main/outputs)下载一份 `trace.html`，在本地打开即可回放工具调用和掩码编辑过程。 |
| **用文字指定分割对象** | 跟着 [SAM 3 Agent notebook](https://github.com/facebookresearch/sam3/blob/main/examples/sam3_agent.ipynb) 处理单张图像，或用 [VASA](https://github.com/Wayne2Wang/VASA) 多轮编辑同一张掩码。两者都需要模型权重和视觉语言模型服务。 |
| **给编程 Agent 接上分割工具** | [SAM 3 Segmentation Skill](https://github.com/lillyguisnet/sam3-segmentation) 提供复核二维图像的命令行工具，[nnInteractive Agent](https://github.com/MIC-DKFZ/nninteractive-agent) 通过 MCP 提供三维工具。 |
| **标注三维医学影像** | 查看 [nnInteractive 网页演示的配置说明](https://github.com/MIC-DKFZ/nninteractive-agent#web-demo)，或在 [agentic-segmentation](https://github.com/sameed-khan/agentic-segmentation) 中查看 MRI 实验轨迹。 |
| **选择医学模型或提示** | [MedSegAgent](https://github.com/uni-medical/MedSegAgent) 选择模型和标签，[MedSAM-Agent](https://github.com/CUHK-AIM-Group/MedSAM-Agent) 决定加点、画框还是停止。 |
| **分割显微图像** | [GenCellAgent](https://github.com/yuxi120407/GenCELLAgent) 选择分割器，[ask-to-mask](https://github.com/janelia-cellmap/ask-to-mask) 根据视觉语言模型的评审结果修正掩码。 |
| **提取农田区域** | [FarmSeeker](https://github.com/WithoutOcean/FarmSeeker) 遇到难以辨认的区域时，会调取其他日期的影像辅助判断。 |
| **评估工作流** | 在 [agentic-segmentation](https://github.com/sameed-khan/agentic-segmentation) 中查看预设和轨迹。[BIABench](https://github.com/BIABench/BIABench) 对 16 个生物图像任务的过程和结果分别评分。 |

<a name="browse"></a>

## 分类浏览

| 分类 | 能回答什么问题 | 条目数 |
| :--- | :--- | ---: |
| [Agent 与应用](#agents--applications) | 谁选择工具、编辑掩码或决定停止？ | 13 |
| [运行框架](#harnesses--frameworks) | 如何控制和记录一次运行？ | 2 |
| [工具与集成](#tools--integrations) | Agent 能调用什么工具、查看哪些结果？ | 10 |
| [评测与基准](#evaluation--benchmarks) | 具体评估什么？含 1 个独立基准和 5 个项目内基准。 | 1 + 5 |
| [示例与教程](#examples--tutorials) | 去哪里看演示、回放或跟着 notebook 操作？ | 3 |
| [论文与综述](#papers--surveys) | 哪些研究关注 Agent 的决策和反馈？ | 4 |
| [相关资源](#related-resources) | 33 条收录范围以外的模型后端和相关工作 | 9 |

[概览](#overview) · [标签说明](#design-space) · [观察](#patterns) · [维护](#maintenance) · [待解问题](#open-questions) · [参与贡献](#contributing) · [使用声明](#usage-notice)

<a name="overview"></a>

## 收录范围

**看到掩码后，Agent 会做什么？** 在分割闭环里，Agent 调用分割工具、检查返回的掩码，再决定调整提示、编辑掩码或结束任务。

有些系统在分割前就完成了决策，例如为请求选择模型。清单也收录这类系统，以及配套的工具、运行框架和基准。各条目会说明它们承担的角色，独立的分割模型见[相关资源](#related-resources)。

<a name="design-space"></a>

## 标签说明

章节对应条目的**角色**。项目表中的**范围**一栏从左到右依次标出影像领域、提示形式和数据维度。

| 维度 | 取值 |
| :--- | :--- |
| **角色** | Agent 与应用 · 运行框架 · 工具 / 集成 · 基准 · 示例 · 论文 |
| **领域** | 自然图像 · 医学 · 遥感 · 显微成像 · 视频 |
| **提示形式** | 文本 · 点 · 框 · 掩码 · 交互 · 无提示 |
| **维度** | 2D · 3D · 视频 |

<a name="patterns"></a>

## 从条目中看决策与反馈

- **哪一步需要决策？** MedSegAgent 在分割前选择模型。MedSAM-Agent 决定下一轮用什么提示或何时停止。LORE 根据当前掩码和误差残差选择修正方式。
- **Agent 能看到什么？** nnInteractive Agent 提供三维渲染图，ComfyUI Segmentation Agent 展示带编号的候选掩码，ask-to-mask 用视觉语言模型评审生成的掩码。
- **评测衡量什么？** MedSegAgent 看模型选得准不准，SegAgent 看掩码重叠程度，BIABench 对工作流和结果分别评分。详见[评测与基准](#evaluation--benchmarks)。
- **覆盖哪些领域？** 13 个 Agent 条目中有 6 个涉及医学影像，10 个工具中有 3 个涉及医学影像。工业检测仍是[待解问题](#open-questions)。

<a name="agents--applications"></a>

## Agent 与应用

这些系统做决策的时机各不相同，有的在收到请求时选择模型，有的在看到掩码后决定如何修正。

| 项目 | 实际提供的能力 | 范围 |
| :--- | :--- | :--- |
| **[VASA](https://github.com/Wayne2Wang/VASA)** · [论文](https://arxiv.org/abs/2605.19410) | 视觉语言模型（VLM）检查同一张掩码，并调用 SAM 3 反复编辑。每次运行都记录工具调用，供回放查看。 | `Natural images` · `Text` · `2D` |
| **[MedSAM-Agent](https://github.com/CUHK-AIM-Group/MedSAM-Agent)** · [论文](https://arxiv.org/abs/2602.03320) | Qwen3-VL 决定添加前景点、背景点、提示框或提前停止。附推理脚本和多轮强化学习训练方案。 | `Medical` · `Points` `Boxes` · `2D` |
| **[MedSegAgent](https://github.com/uni-medical/MedSegAgent)** | 根据文本请求选择 nnU-Net 模型和标签 ID。TotalSegAgent 分支可执行 CT/MR 分割并展示结果。 | `Medical` · `Text` · `3D` |
| **[SegAgent](https://github.com/aim-uofa/SegAgent)** · [论文](https://arxiv.org/abs/2503.08625) | 模仿人工标注轨迹，通过多轮交互逐步修正掩码。提供权重、推理代码和 HLMAT 轨迹数据。 | `Natural images` · `Text` `Interactive` · `2D` |
| **[VoxelSage](https://github.com/ZJUMAI/VoxelSage)** · [论文](https://arxiv.org/abs/2609.37648) | 语言 Agent 调用 VISTA3D 或 TotalSegmentator 分割腹部 CT，并支持测量、选择关键切片和三维重建。 | `Medical` · `Text` `Interactive` · `3D` |
| **[GenCellAgent](https://github.com/yuxi120407/GenCELLAgent)** | 根据显微图像的特点，从六种分割器中选择一种。VLM 对结果评分，系统可记住配置并接受人工修正。 | `Microscopy` · `Text` `Interactive` · `2D` |
| **[ask-to-mask](https://github.com/janelia-cellmap/ask-to-mask)** | VLM 编写提示，评审模型检查掩码并指导下一轮修正。三维掩码由 SAM 3 在相互垂直的切面上预测后投票生成。 | `Microscopy` · `Text` `Points` · `2D` `3D` |
| **[FarmSeeker](https://github.com/WithoutOcean/FarmSeeker)** | 遇到难以辨认的农田区域时，调取更多影像，结合不同日期的信息推理，再用 SAM 2.1 修正掩码。 | `Remote sensing` · `Text` `Masks` · `2D` |
| **[Refer-Agent](https://github.com/iSEE-Laboratory/Refer-Agent)** · [论文](https://arxiv.org/abs/2602.03595) | 多个 Agent 先核对目标描述，再由 SAM 2 沿视频帧传播掩码。 | `Video` · `Text` · `Video` |
| **[Agentic-SAM](https://github.com/mdialameh/Agentic-SAM)** | 用 LangGraph 编排 SAM 3、Medical-SAM3 和 MedSAM2，按框分割 PTMC，在 RFA 视频中跟踪目标并实时记录。 | `Medical` · `Text` `Boxes` · `2D` |
| **[MMedAgent](https://github.com/Wangyixinxin/MMedAgent)** · [论文](https://aclanthology.org/2024.findings-emnlp.510/) | 根据医学图像任务选择专用工具。分割时，框提示调用 MedSAM，文本提示调用 Grounding DINO 和 MedSAM。 | `Medical` · `Text` `Boxes` · `2D` |
| **[Change-Agent](https://github.com/Chen-Yang-Liu/Change-Agent)** · [论文](https://ieeexplore.ieee.org/document/10591792) | 将双时相影像问题交给变化解译模型，返回变化掩码和描述，并回答追问。后续问答不修正掩码。 | `Remote sensing` · `Text` · `2D` |
| **[LORE](https://github.com/nourhanb/LORE-Interactive-Agentic-Segmentation-Framework-)** | 根据当前掩码、误差残差和形状，决定请求点、框、涂鸦还是停止。目前仅发布了 Agent 代码。 | `Medical` · `Interactive` · `3D` |

[↑ 返回分类浏览](#browse)

<a name="harnesses--frameworks"></a>

## 运行框架

规划、代码生成与测试、预设、轨迹、预算、重试与评测划分。通用框架只有在仓库中能看到具体分割集成时才收录。

| 项目 | 实际提供的能力 | 范围 |
| :--- | :--- | :--- |
| **[VisionAgent](https://github.com/landing-ai/vision-agent)** | 规划视觉任务、生成调用工具（含基于 SAM 2 的实例分割与视频跟踪）的 Python、执行测试并迭代；仓库简介已标注 deprecated。 | `Natural images` · `Text` · `2D` |
| **[agentic-segmentation](https://github.com/sameed-khan/agentic-segmentation)** | 通用编码 Agent 通过 `seg_*` 工具驱动 nnInteractive 做 3D MRI 肿瘤分割；带版本的预设、逐次轨迹、评测划分与实验日志。 | `Medical` · `Interactive` · `3D` |

**说明。** `VisionAgent` 文档完整、工具清单真实，但不建议在已废弃的仓库上开展新工作。`agentic-segmentation` 默认分支是 `integrate`，较重的运行产物用 DVC 管理，README 把工作定位为调查研究而非产品。

[↑ 返回分类浏览](#browse)

<a name="tools--integrations"></a>

## 工具与集成

Agent 可以调用的后端、MCP 服务器、skill、插件与固定管线。这一节的重点是宿主（谁调用）与后端（谁计算）；包装器不是 Agent。

| 项目 | 实际提供的能力 | 范围 |
| :--- | :--- | :--- |
| **[SAM 3](https://github.com/facebookresearch/sam3)** | Meta 的可提示概念模型，内置 Agent 包：MLLM 调用 `segment_phrase`、`examine_each_mask`、`select_masks`、`report_no_mask`。 | `Natural images` · `Text` `Points` `Boxes` · `2D` |
| **[nnInteractive Agent](https://github.com/MIC-DKFZ/nninteractive-agent)** · [论文](https://arxiv.org/abs/2610.31080) | MCP 服务器加 Agent Skill：宿主 Agent 用涂鸦、框和点提示 nnInteractive，查看 3D 渲染，撤销并修正。 | `Medical` `Microscopy` · `Interactive` · `3D` |
| **[SAM 3 Segmentation Skill](https://github.com/lillyguisnet/sam3-segmentation)** | 把 SAM 3 封装成分阶段 CLI 命令——find、click、everything，再到 audit、select、review-sheets、refine、export——决策可撤销。 | `Natural images` · `Text` `Points` `Boxes` · `2D` |
| **[ComfyUI Segmentation Agent](https://github.com/adambarbato/ComfyUI-Segmentation-Agent)** | ComfyUI 节点：视觉 LLM 把角色描述拆成 SAM 3 短语，检查带编号的候选掩码并选定子集。 | `Natural images` · `Text` · `2D` |
| **[Grounded SAM 2](https://github.com/IDEA-Research/Grounded-SAM-2)** | 固定的 Grounding DINO 或 Florence-2 → SAM 2 管线，用于开放词表掩码与视频跟踪；没有反馈闭环。 | `Natural images` `Video` · `Text` · `2D` `Video` |
| **[proofreader-mcp](https://github.com/janelia-cellmap/proofreader-mcp)** | MCP 服务器：按过合并、过分割、垃圾或误分类的可能程度排序，交给宿主 LLM 判断并记录人工结论；自身不跑模型。 | `Microscopy` · `No prompt` · `3D` |
| **[gfm-mcp](https://github.com/yuyi1008688/gfm-mcp)** | 地理空间基础模型的 MCP 工具：建筑与水体分割、目标与变化检测、零样本分类与嵌入，可在 CPU 上跑。 | `Remote sensing` · `Text` · `2D` |
| **[MCP-Slicer](https://github.com/zhaoyouj/mcp-slicer)** | 驱动 3D Slicer 的 MCP 服务器：列出 MRML 节点、在 Slicer 内执行 Python、截取切片与 3D 截图以闭环。 | `Medical` · `No prompt` · `3D` |
| **[BioImage-Agent](https://github.com/llnl/bioimage-agent)** | napari 插件：通过 MCP 暴露查看器，让外部 Agent 检查图像并从另一个进程调用 napari 公共 API。 | `Microscopy` · `No prompt` · `2D` |
| **[MedMCP](https://github.com/medmcp/medmcp)** | 本地部署的 Agent 工作台：本地模型规划、可安装工具栈计算、查看器显示分割叠加；默认数据不出本机。 | `Medical` · `Text` · `3D` |

**说明。** `SAM 3` 权重需接受 Hugging Face 条款，仓库使用 Meta 自定义许可证。`SAM 3 Segmentation Skill` 按作者自述主要由 AI 编写，`ComfyUI Segmentation Agent` 的测试文件导入了仓库里不存在的类。`gfm-mcp` 为 GPL-3.0，`MedMCP` 声明未获临床使用许可。

[↑ 返回分类浏览](#browse)

<a name="evaluation--benchmarks"></a>

## 评测与基准

测什么很关键：脚本跑通、模型自评掩码、对照人工标注的准确率，是三件不同的事。

| 基准 | 测什么 | 范围 |
| :--- | :--- | :--- |
| **[BIABench](https://github.com/BIABench/BIABench)** · [论文](https://arxiv.org/abs/2609.34274) | 16 个源自已发表研究的真实生物图像分析任务，同时评结果与过程，统一 `run(instruction, input_dir, output_dir)` 接口。 | `Microscopy` · `Text` · `2D` |

**已收录项目自带的基准**以交叉链接呈现、不重复计为条目，因为一个项目在本清单中只保留一行。

| 基准 | 所属项目 | 测什么 |
| :--- | :--- | :--- |
| [nnInteractive Agent benchmark](https://github.com/MIC-DKFZ/nninteractive-agent/blob/master/benchmark/README.md) | nnInteractive Agent | Claude Code 与 Codex 驱动 nnInteractive 在 14 个公开 CT、MRI、PET、micro-CT 影像、51 个目标上的平均 Dice。 |
| [HLMAT 评测](https://github.com/aim-uofa/SegAgent/blob/main/evaltools/eval.md) | SegAgent | 类人点击轨迹之后的掩码质量，用仓库自带 IoU 脚本计分。 |
| [MSTT-199 与 BEAMSTER 划分](https://github.com/sameed-khan/agentic-segmentation/tree/integrate/eval) | agentic-segmentation | 编码 Agent 在 3D MRI 上分割软组织肿瘤与脑转移，附逐次得分与轨迹。 |
| [GSFS-Bench](https://github.com/WithoutOcean/FarmSeeker) | FarmSeeker | 带推理—查询的耕地分割；数据集尚未发布。 |
| [MedSegAgent 模型选择测试集](https://github.com/uni-medical/MedSegAgent/blob/main/evaluate.py) | MedSegAgent | 路由流水线的数据集命中率，不是掩码 Dice。 |

[↑ 返回分类浏览](#browse)

<a name="examples--tutorials"></a>

## 示例与教程

以下示例来自已收录项目，涵盖 notebook、运行回放和网页演示。

| 示例 | 能得到什么 | 来源与范围 |
| :--- | :--- | :--- |
| **[SAM 3 Agent notebook](https://github.com/facebookresearch/sam3/blob/main/examples/sam3_agent.ipynb)** | 官方 Notebook：构建 SAM 3、接入 vLLM 部署的 Qwen3-VL、运行 `run_single_image_inference`，保存预测、掩码与 Agent 历史。 | SAM 3 · `Natural images` · `Text` · `2D` |
| **[VASA 演示与 trace 查看器](https://github.com/Wayne2Wang/VASA/tree/main/outputs)** | 三条已录制查询；打开 `trace.html` 即可回放规划、工具调用与掩码编辑，无需运行任何代码。 | VASA · `Natural images` · `Text` · `2D` |
| **[nnInteractive Agent 网页演示](https://github.com/MIC-DKFZ/nninteractive-agent#web-demo)** | 浏览器聊天界面套用同一套 MCP 工具与 skill，配合实时 2D/3D 视图，无需自备 Agent。 | nnInteractive Agent · `Medical` · `Interactive` · `3D` |

[↑ 返回分类浏览](#browse)

<a name="papers--surveys"></a>

## 论文与综述

这里收录与分割 Agent 直接相关的研究。已有项目条目的论文可在对应项目名旁找到。

| 工作 | 贡献 | 范围 |
| :--- | :--- | :--- |
| **[RSAgent](https://arxiv.org/abs/2512.24023)** | Agent 式 MLLM：多轮调用分割工具箱、观察视觉反馈并修正空间假设；未找到公开代码仓库。 | `Natural images` · `Text` · `2D` |
| **[RSure-Agent](https://github.com/AIRS101/RSure-Agent)** · [论文](https://arxiv.org/abs/2610.04836) | 遥感 Agent：在复用工具观测前先校验，以减少误差传播；核心工具调用与校验代码仍标注为未发布。 | `Remote sensing` · `Text` · `2D` |
| **[VoxelPrompt](https://arxiv.org/abs/2410.08397)** | 面向 3D 医学影像的视觉语言 Agent：向冻结的分割网络输出可执行指令；未找到公开代码仓库。 | `Medical` · `Text` · `3D` |
| **[SEER](https://github.com/Ztrura/SEER)** · [论文](https://arxiv.org/abs/2603.08215) | 推理模型：把临床语言落到图像证据并输出可供分割骨干执行的目标规格；已发布权重、推理代码与评测划分。 | `Medical` · `Text` · `3D` |

[↑ 返回分类浏览](#browse)

<a name="related-resources"></a>

## 相关资源

有用但不在收录边界内：模型层、相邻 Agent 方向，以及不按分割计分的基准。

| 资源 | 为什么外链 |
| :--- | :--- |
| [awesome-semantic-segmentation](https://github.com/mrgloom/awesome-semantic-segmentation) | 传统的分割模型、数据集与工具索引——本清单刻意不收的模型层。 |
| [Awesome-Segment-Anything](https://github.com/liliu-avril/Awesome-Segment-Anything) | 可提示分割论文，含 SAM 系列与交互式分割。 |
| [awesome-medical-imaging-agents](https://github.com/Nanboy-Ronan/awesome-medical-imaging-agents) | 医学影像 Agent 的广泛索引，设有分割与标注专节。 |
| [Awesome-Multimodal-Agent](https://github.com/OpenEnvision/Awesome-Multimodal-Agent) | 多模态 Agent 论文，与工具调用型分割 Agent 相邻。 |
| [SAM 2](https://github.com/facebookresearch/sam2) | 可提示的图像与视频分割后端，上文多个系统在用。 |
| [nnInteractive](https://github.com/MIC-DKFZ/nnInteractive) | nnInteractive Agent 背后的 3D 交互式分割框架。 |
| [MedSAM2](https://github.com/bowang-lab/MedSAM2) | 医学可提示分割与跟踪模型，被上文医学 Agent 当作后端。 |
| [Seg-Zero](https://github.com/JIA-Lab-research/Seg-Zero) | 带独立掩码解码器的推理链分割；没有工具闭环，因此只作外链。 |
| [ThinkGeo](https://github.com/mbzuai-oryx/ThinkGeo) | 工具增强遥感 Agent 基准；不按分割质量计分。 |

[↑ 返回分类浏览](#browse)

<a name="maintenance"></a>

## 维护方式

每个候选项目都经过以下三步资料核查。

1. **发现。** 检索 GitHub 与上面列出的 awesome 清单，再沿论文与项目链接找到仓库和演示。
2. **取证。** 阅读项目自己的 README；当条目声称存在某个闭环时，再读实现它的源码——工具定义、Agent 步骤、反馈处理、评测脚本。全程不克隆、不安装、不执行。
3. **记录。** 写出条目，并把完整描述、标签、状态、核验日期与证据链接存入 [data/resources.json](data/resources.json)。

状态（`Active`、`Early`、`Paper only` 等）和最后核验日期保存在这份 JSON 记录里，而不是印在每一行表格上，这样表格保持可读；已废弃或仅有论文的条目会在描述里直接说明。复查只更新真正重读过的行，并把变动记录到 [docs/research-notes.md](docs/research-notes.md)。当前快照的最后核验日期是 **2026-11-05**。

[网页版](https://qingchenzhguang.github.io/awesome-agentic-segmentation/)由同一份 JSON 通过 `python scripts/build_site.py` 生成；数据改动后重新构建 `index.html` 即可同步。

<a name="open-questions"></a>

## 待解问题

- **独立评测。** BIABench 是本清单里唯一的独立基准；Agent 系统的证据大多由作者自己跑出。
- **工业检测。** 没有核验到具备可检查工具闭环的 Agent 系统，因此该栏目有意留空，而不是拿模型填充。
- **许可证。** 未逐项核验；有的仓库 README 与元数据冲突，有的根目录根本没有许可证文件。
- **运行验证。** 这里没有安装或运行任何项目，因此没有任何一行声称“可用”；脚本跑通不等于掩码质量好。
- **工具与 skill 评测。** MCP 服务器和 Agent skill 几乎没有第三方评测，证据来自作者自述。

<a name="contributing"></a>

## 参与贡献

仓库已公开，但暂未开放外部贡献流程。收录标准、分类规则、表格格式、来源要求与维护流程见 [CONTRIBUTING.md](CONTRIBUTING.md)；维护 Agent 请先读 [AGENTS.md](AGENTS.md)。要点是：每行要有规范链接、角色、一句事实性概述与标签，证据记录在 [data/resources.json](data/resources.json)，不确定的内容保持 `unknown`。

<a name="usage-notice"></a>

## 使用声明

**本清单尚未选择开源许可证。** 清单公开可读，但在选定许可证之前，不授予转载或复用本汇编的权利。每个被链接项目仍适用其自身许可证，使用前请自行确认。本仓库没有搬运第三方 README、图片、数据集或代码，也不包含权重与数据集。

本清单不构成医学、安全或合规建议，没有任何条目经过临床评估。

---

**33 条** · **5 个项目内基准** · **9 条相关资源** · 结构化数据见 [data/resources.json](data/resources.json) · 筛选与被排除候选见 [docs/research-notes.md](docs/research-notes.md)
