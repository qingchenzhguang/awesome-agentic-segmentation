<h1 align="center">Awesome Agentic Segmentation</h1>

<p align="center">
  <a href="#browse"><img src="https://img.shields.io/badge/%E6%9D%A1%E7%9B%AE-33-087e78?labelColor=0c2030" alt="33 条"></a>
  <a href="#design-space"><img src="https://img.shields.io/badge/%E9%A2%86%E5%9F%9F-5-087e78?labelColor=0c2030" alt="5 个影像领域"></a>
</p>

<p align="center">
  <a href="#start-here"><strong>按任务</strong></a> ·
  <a href="#decisions">决策图</a> ·
  <a href="#browse">分类</a> ·
  <a href="README.md">English</a> ·
  <a href="https://qingchenzhguang.github.io/awesome-agentic-segmentation/">网站</a>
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

<a name="decisions"></a>

## 决策图

**Agent 能改变什么？** 下图用四个例子展示不同的决策。一个系统可能承担多种任务，[项目表](#agents--applications)为每个系统选取一条能从源码追溯的决策路径。

![MedSegAgent 选择工具，Refer-Agent 确认目标，MedSAM-Agent 调整提示，VASA 编辑掩码。](assets/decisions.svg)

[按决策类型筛选](https://qingchenzhguang.github.io/awesome-agentic-segmentation/#decisions) · [对照 13 个 Agent](#agents--applications)

<a name="design-space"></a>

## 标签说明

章节对应条目的**角色**。简介下方的标签依次表示影像领域、提示形式和数据维度。

| 维度 | 取值 |
| :--- | :--- |
| **角色** | Agent 与应用 · 运行框架 · 工具 / 集成 · 基准 · 示例 · 论文 |
| **领域** | 自然图像 · 医学 · 遥感 · 显微成像 · 视频 |
| **提示形式** | 文本 · 点 · 框 · 掩码 · 交互 · 无提示 |
| **维度** | 2D · 3D · 视频 |

<a name="patterns"></a>

## 从条目中看决策与反馈

- **同样是得分，来源有别。** ask-to-mask 用评审模型估计掩码质量。LORE 的评测脚本会把对照参考掩码计算的 Dice 交给策略，因此该评测依赖标注。
- **Agent 能看到什么？** nnInteractive Agent 提供三维渲染图，ComfyUI Segmentation Agent 展示带编号的候选掩码，ask-to-mask 用视觉语言模型评审生成的掩码。
- **评测衡量什么？** MedSegAgent 看模型选得准不准，SegAgent 看掩码重叠程度，BIABench 对工作流和结果分别评分。详见[评测与基准](#evaluation--benchmarks)。
- **覆盖哪些领域？** 13 个 Agent 条目中有 6 个涉及医学影像，10 个工具中有 3 个涉及医学影像。工业检测仍是[待解问题](#open-questions)。

<a name="agents--applications"></a>

## Agent 与应用

点击项目名下的**工具、目标、提示、掩码**链接，可查看对应版本中实现这一步决策的源码。

| 项目 | 实际提供的能力 |
| :--- | :--- |
| **[VASA](https://github.com/Wayne2Wang/VASA)** · [论文](https://arxiv.org/abs/2605.19410)<br>[掩码 ↗](https://github.com/Wayne2Wang/VASA/blob/7310a0b0c6a876ff39a272f2398caf0234fe289e/src/engine/agent_core.py#L865-L960) | 视觉语言模型增删或替换 SAM 3 候选区域，再查看更新后的掩码叠加图。<br>`Natural images` · `Text` · `2D` |
| **[MedSAM-Agent](https://github.com/CUHK-AIM-Group/MedSAM-Agent)** · [论文](https://arxiv.org/abs/2602.03320)<br>[提示 ↗](https://github.com/CUHK-AIM-Group/MedSAM-Agent/blob/bfb43bece3527858ecde1468e8675cef9fabfac8/infer/unibiomed_inference_toolusing.py#L375-L452) | Qwen3-VL 依据上一轮掩码选择前景点、背景点、框或提前停止。<br>`Medical` · `Points` `Boxes` · `2D` |
| **[MedSegAgent](https://github.com/uni-medical/MedSegAgent)**<br>[工具 ↗](https://github.com/uni-medical/MedSegAgent/blob/08dfcf3bffd45a8594d8fc06cc1b3af903fe93d8/agents/c2f_tree_search.py#L461-L480) | 按请求选择 nnU-Net 模型和标签 ID。路由测试统计数据集命中率。<br>`Medical` · `Text` · `3D` |
| **[SegAgent](https://github.com/aim-uofa/SegAgent)** · [论文](https://arxiv.org/abs/2503.08625)<br>[提示 ↗](https://github.com/aim-uofa/SegAgent/blob/21eca0a76a800440f3e4d8a8300b65f59f8dc782/evaltools/refcocog_eval.py#L503-L606) | 模仿人工标注轨迹，根据上一轮掩码选择下一次点击位置，交给 SimpleClick。<br>`Natural images` · `Text` `Interactive` · `2D` |
| **[VoxelSage](https://github.com/ZJUMAI/VoxelSage)** · [论文](https://arxiv.org/abs/2609.37648)<br>[工具 ↗](https://github.com/ZJUMAI/VoxelSage/blob/f559cb54409a4c2a8ef7b4ef24e25b174f43a299/Port_A/core/server.py#L1787-L1830) | 调用腹部 CT 分析技能，分析调用失败的原因，并提供交互式掩码编辑器。<br>`Medical` · `Text` `Interactive` · `3D` |
| **[GenCellAgent](https://github.com/yuxi120407/GenCELLAgent)**<br>[提示 ↗](https://github.com/yuxi120407/GenCELLAgent/blob/c71f69d9a50c9d925b37806e1032940e62a32c2b/Scenario_Automatic/test_all_feedback.py#L867-L940) | 在细胞器反馈脚本中，视觉评审模型根据分割结果指导下一轮 SAM 3 提示的生成。<br>`Microscopy` · `Text` `Interactive` · `2D` |
| **[ask-to-mask](https://github.com/janelia-cellmap/ask-to-mask)**<br>[提示 ↗](https://github.com/janelia-cellmap/ask-to-mask/blob/48210848d7857b736070741e6919f775638fd25f/src/ask_to_mask/agents/loop.py#L308-L344) | 评审模型给掩码打分，系统据此接受结果、改写提示或调整提示点。<br>`Microscopy` · `Text` `Points` · `2D` `3D` |
| **[FarmSeeker](https://github.com/WithoutOcean/FarmSeeker)**<br>[掩码 ↗](https://github.com/WithoutOcean/FarmSeeker/blob/0ab2ba620fb0c318def90ef8414b0c0b5d0178d0/FarmSeeker/module/FarmSeeker_Retrieve_reason_offline.py#L209-L234) | 为难以判断的农田区域检索更多影像，再添加或删去 SAM 2.1 分割出的区域。<br>`Remote sensing` · `Text` `Masks` · `2D` |
| **[Refer-Agent](https://github.com/iSEE-Laboratory/Refer-Agent)** · [论文](https://arxiv.org/abs/2602.03595)<br>[目标 ↗](https://github.com/iSEE-Laboratory/Refer-Agent/blob/2df842c251b26213963e97408204a0969bcf6d1b/eval/Ovis_infer_refytb.py#L1279-L1355) | 根据关键帧上候选框的检查结果改写目标描述，再由 SAM 2 跟踪。<br>`Video` · `Text` · `Video` |
| **[Agentic-SAM](https://github.com/mdialameh/Agentic-SAM)**<br>[工具 ↗](https://github.com/mdialameh/Agentic-SAM/blob/9588b5ced4447d0e5983daf240261407e96d3b7b/agent_api/tools.py#L242-L268) | 编排超声分割工具。模型收到边界框、分数和缓存掩码的引用。<br>`Medical` · `Text` `Boxes` · `2D` |
| **[MMedAgent](https://github.com/Wangyixinxin/MMedAgent)** · [论文](https://aclanthology.org/2024.findings-emnlp.510/)<br>[工具 ↗](https://github.com/Wangyixinxin/MMedAgent/blob/d5ae05c4d4351253d6c464a704dcb71caa461acb/llava/serve/gradio_web_server_mmedagent.py#L476-L518) | 框提示可调用 MedSAM，文本提示可调用 Grounding DINO 和 MedSAM。<br>`Medical` · `Text` `Boxes` · `2D` |
| **[Change-Agent](https://github.com/Chen-Yang-Liu/Change-Agent)** · [论文](https://ieeexplore.ieee.org/document/10591792)<br>[工具 ↗](https://github.com/Chen-Yang-Liu/Change-Agent/blob/68cbaa7f388b36e4fc10872f7a2911482d26ae5b/lagent-main/lagent/actions/image_change_interpreter.py#L84-L128) | 调用变化解译工具处理双时相影像，后续可用掩码统计目标数量。<br>`Remote sensing` · `Text` · `2D` |
| **[LORE](https://github.com/nourhanb/LORE-Interactive-Agentic-Segmentation-Framework-)**<br>[提示 ↗](https://github.com/nourhanb/LORE-Interactive-Agentic-Segmentation-Framework-/blob/4f31f7c7e9afced811acd2bf487dc5af22ddb83f/src-agentic/test.py#L1019-L1050) | 选择点击、框、涂鸦或停止。评测时策略会读取根据参考标注计算的 Dice。<br>`Medical` · `Interactive` · `3D` |

[↑ 返回分类浏览](#browse)

<a name="harnesses--frameworks"></a>

## 运行框架

规划、代码生成与测试、预设、轨迹、预算、重试与评测划分。通用框架只有在仓库中能看到具体分割集成时才收录。

| 项目 | 实际提供的能力 |
| :--- | :--- |
| **[VisionAgent](https://github.com/landing-ai/vision-agent)** | 规划视觉任务、生成调用工具（含基于 SAM 2 的实例分割与视频跟踪）的 Python、执行测试并迭代；仓库简介已标注 deprecated。<br>`Natural images` · `Text` · `2D` |
| **[agentic-segmentation](https://github.com/sameed-khan/agentic-segmentation)** | 通用编码 Agent 通过 `seg_*` 工具驱动 nnInteractive 做 3D MRI 肿瘤分割；带版本的预设、逐次轨迹、评测划分与实验日志。<br>`Medical` · `Interactive` · `3D` |

**说明。** `VisionAgent` 文档完整、工具清单真实，但不建议在已废弃的仓库上开展新工作。`agentic-segmentation` 默认分支是 `integrate`，较重的运行产物用 DVC 管理，README 把工作定位为调查研究而非产品。

[↑ 返回分类浏览](#browse)

<a name="tools--integrations"></a>

## 工具与集成

Agent 可以调用的后端、MCP 服务器、skill、插件与固定管线。这一节的重点是宿主（谁调用）与后端（谁计算）；包装器不是 Agent。

| 项目 | 实际提供的能力 |
| :--- | :--- |
| **[SAM 3](https://github.com/facebookresearch/sam3)** | Meta 的可提示概念模型，内置 Agent 包：MLLM 调用 `segment_phrase`、`examine_each_mask`、`select_masks`、`report_no_mask`。<br>`Natural images` · `Text` `Points` `Boxes` · `2D` |
| **[nnInteractive Agent](https://github.com/MIC-DKFZ/nninteractive-agent)** · [论文](https://arxiv.org/abs/2610.31080) | MCP 服务器加 Agent Skill：宿主 Agent 用涂鸦、框和点提示 nnInteractive，查看 3D 渲染，撤销并修正。<br>`Medical` `Microscopy` · `Interactive` · `3D` |
| **[SAM 3 Segmentation Skill](https://github.com/lillyguisnet/sam3-segmentation)** | 把 SAM 3 封装成分阶段 CLI 命令——find、click、everything，再到 audit、select、review-sheets、refine、export——决策可撤销。<br>`Natural images` · `Text` `Points` `Boxes` · `2D` |
| **[ComfyUI Segmentation Agent](https://github.com/adambarbato/ComfyUI-Segmentation-Agent)** | ComfyUI 节点：视觉 LLM 把角色描述拆成 SAM 3 短语，检查带编号的候选掩码并选定子集。<br>`Natural images` · `Text` · `2D` |
| **[Grounded SAM 2](https://github.com/IDEA-Research/Grounded-SAM-2)** | 固定的 Grounding DINO 或 Florence-2 → SAM 2 管线，用于开放词表掩码与视频跟踪；没有反馈闭环。<br>`Natural images` `Video` · `Text` · `2D` `Video` |
| **[proofreader-mcp](https://github.com/janelia-cellmap/proofreader-mcp)** | MCP 服务器：按过合并、过分割、垃圾或误分类的可能程度排序，交给宿主 LLM 判断并记录人工结论；自身不跑模型。<br>`Microscopy` · `No prompt` · `3D` |
| **[gfm-mcp](https://github.com/yuyi1008688/gfm-mcp)** | 地理空间基础模型的 MCP 工具：建筑与水体分割、目标与变化检测、零样本分类与嵌入，可在 CPU 上跑。<br>`Remote sensing` · `Text` · `2D` |
| **[MCP-Slicer](https://github.com/zhaoyouj/mcp-slicer)** | 驱动 3D Slicer 的 MCP 服务器：列出 MRML 节点、在 Slicer 内执行 Python、截取切片与 3D 截图以闭环。<br>`Medical` · `No prompt` · `3D` |
| **[BioImage-Agent](https://github.com/llnl/bioimage-agent)** | napari 插件：通过 MCP 暴露查看器，让外部 Agent 检查图像并从另一个进程调用 napari 公共 API。<br>`Microscopy` · `No prompt` · `2D` |
| **[MedMCP](https://github.com/medmcp/medmcp)** | 本地部署的 Agent 工作台：本地模型规划、可安装工具栈计算、查看器显示分割叠加；默认数据不出本机。<br>`Medical` · `Text` · `3D` |

**说明。** `SAM 3` 权重需接受 Hugging Face 条款，仓库使用 Meta 自定义许可证。`SAM 3 Segmentation Skill` 按作者自述主要由 AI 编写，`ComfyUI Segmentation Agent` 的测试文件导入了仓库里不存在的类。`gfm-mcp` 为 GPL-3.0，`MedMCP` 声明未获临床使用许可。

[↑ 返回分类浏览](#browse)

<a name="evaluation--benchmarks"></a>

## 评测与基准

测什么很关键：脚本跑通、模型自评掩码、对照人工标注的准确率，是三件不同的事。

| 基准 | 测什么 |
| :--- | :--- |
| **[BIABench](https://github.com/BIABench/BIABench)** · [论文](https://arxiv.org/abs/2609.34274) | 16 个源自已发表研究的真实生物图像分析任务，同时评结果与过程，统一 `run(instruction, input_dir, output_dir)` 接口。<br>`Microscopy` · `Text` · `2D` |

**已收录项目自带的基准**以交叉链接呈现、不重复计为条目，因为一个项目在本清单中只保留一行。

| 基准 | 测什么 |
| :--- | :--- |
| [nnInteractive Agent benchmark](https://github.com/MIC-DKFZ/nninteractive-agent/blob/master/benchmark/README.md)<br><sub>nnInteractive Agent</sub> | Claude Code 与 Codex 驱动 nnInteractive 在 14 个公开 CT、MRI、PET、micro-CT 影像、51 个目标上的平均 Dice。 |
| [HLMAT 评测](https://github.com/aim-uofa/SegAgent/blob/main/evaltools/eval.md)<br><sub>SegAgent</sub> | 类人点击轨迹之后的掩码质量，用仓库自带 IoU 脚本计分。 |
| [MSTT-199 与 BEAMSTER 划分](https://github.com/sameed-khan/agentic-segmentation/tree/integrate/eval)<br><sub>agentic-segmentation</sub> | 编码 Agent 在 3D MRI 上分割软组织肿瘤与脑转移，附逐次得分与轨迹。 |
| [GSFS-Bench](https://github.com/WithoutOcean/FarmSeeker)<br><sub>FarmSeeker</sub> | 带推理—查询的耕地分割；数据集尚未发布。 |
| [MedSegAgent 模型选择测试集](https://github.com/uni-medical/MedSegAgent/blob/main/evaluate.py)<br><sub>MedSegAgent</sub> | 路由流水线的数据集命中率，不是掩码 Dice。 |

[↑ 返回分类浏览](#browse)

<a name="examples--tutorials"></a>

## 示例与教程

以下示例来自已收录项目，涵盖 notebook、运行回放和网页演示。

| 示例 | 能得到什么 |
| :--- | :--- |
| **[SAM 3 Agent notebook](https://github.com/facebookresearch/sam3/blob/main/examples/sam3_agent.ipynb)** | 用 SAM 3 和 Qwen3-VL 对单张图像执行文本查询，保存掩码与 Agent 历史。<br>SAM 3 · `Natural images` · `Text` · `2D` |
| **[VASA 演示与 trace 查看器](https://github.com/Wayne2Wang/VASA/tree/main/outputs)** | 三条已录制查询；打开 `trace.html` 即可回放规划、工具调用与掩码编辑，无需运行任何代码。<br>VASA · `Natural images` · `Text` · `2D` |
| **[nnInteractive Agent 网页演示](https://github.com/MIC-DKFZ/nninteractive-agent#web-demo)** | 浏览器聊天界面套用同一套 MCP 工具与 skill，配合实时 2D/3D 视图，无需自备 Agent。<br>nnInteractive Agent · `Medical` · `Interactive` · `3D` |

[↑ 返回分类浏览](#browse)

<a name="papers--surveys"></a>

## 论文与综述

这里收录与分割 Agent 直接相关的研究。已有项目条目的论文可在对应项目名旁找到。

| 工作 | 贡献 |
| :--- | :--- |
| **[RSAgent](https://arxiv.org/abs/2512.24023)** | Agent 式 MLLM：多轮调用分割工具箱、观察视觉反馈并修正空间假设；未找到公开代码仓库。<br>`Natural images` · `Text` · `2D` |
| **[RSure-Agent](https://github.com/AIRS101/RSure-Agent)** · [论文](https://arxiv.org/abs/2610.04836) | 遥感 Agent：在复用工具观测前先校验，以减少误差传播；核心工具调用与校验代码仍标注为未发布。<br>`Remote sensing` · `Text` · `2D` |
| **[VoxelPrompt](https://arxiv.org/abs/2410.08397)** | 面向 3D 医学影像的视觉语言 Agent：向冻结的分割网络输出可执行指令；未找到公开代码仓库。<br>`Medical` · `Text` · `3D` |
| **[SEER](https://github.com/Ztrura/SEER)** · [论文](https://arxiv.org/abs/2603.08215) | 推理模型：把临床语言落到图像证据并输出可供分割骨干执行的目标规格；已发布权重、推理代码与评测划分。<br>`Medical` · `Text` · `3D` |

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

状态（`Active`、`Early`、`Paper only` 等）和最后核验日期保存在这份 JSON 记录里，而不是印在每一行表格上，这样表格保持可读；已废弃或仅有论文的条目会在描述里直接说明。复查只更新真正重读过的行，并把变动记录到 [docs/research-notes.md](docs/research-notes.md)。全量核查日期为 **2026-11-05**，其中 13 个 Agent 的源码于 **2026-12-14** 复查。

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
