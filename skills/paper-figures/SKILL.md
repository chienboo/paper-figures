---
name: paper-figures
license: Noncommercial research and study only. See LICENSE.md for terms and exclusions.
description: "用 FigCraft 绘制、重画或评审论文插图，包括系统架构、任务流程、智能体协作、模型结构与方法总览。支持局部精修、去 AI 味和查找顶会原图。Draw, refine, or critique paper figures, including system diagrams, workflows, model architectures, method overviews, frameworks and teasers. Plot supplied results on request."
---

# FigCraft

从作者的方法、代码、草图或现有图出发。图中沿用论文术语和语言，讨论时用用户的语言。优先遵守指定的尺寸、格式和保留项。

## 按读者要看懂的关系选图

遇到 Overview、Framework 或“框架图”，先从材料里找出作者想讲清的贡献。同一张图可以既是方法总览，也是系统架构图。选一个最重要的问题组织画面，其他关系放在对应位置，必要时放大局部。

新画或重构时，先从[随包图库](references/index.md)打开关系相近的论文原图，优先看顶会获奖论文。实际查看 PNG，观察哪里占地最大、哪些对象前后对齐、箭头接在哪里，再用作者的材料构图。

| 读者的问题 | 画面重点 | 对照原图 |
| --- | --- | --- |
| [系统架构](references/architecture.md) · 谁负责什么？ | 按职责划分组件，画清接口、共享资源和读写方向。 | [M11 工具调用](assets/papers/M11.png) · [E06 系统边界](assets/papers/E06.png) |
| [任务流程](references/overview.md) · 一次任务怎样完成？ | 跟着同一个对象画出关键产物、分支、汇合与终点。 | [M13 两步精修](assets/papers/M13.png) · [M03 回退](assets/papers/M03.png) |
| [交互与反馈](references/agent-systems.md) · 哪次返回改变了下一步？ | 对齐参与者，画一次请求、返回与状态变化，标清重试和退出条件。 | [M11 交互环](assets/papers/M11.png) · [E03 一轮协作](assets/papers/E03.png) |
| [模型结构](references/architecture.md#模型结构) · 表示经过哪些计算？ | 追踪特征、算子、参数共享和分支融合。 | [A01 交替注意力](assets/papers/A01.png) · [A04 分层结构](assets/papers/A04.png) |
| [局部机制](references/diagram-review.md#把关键操作画出来) · 核心操作改变了什么？ | 固定参照物，只突出受操作影响的部分。 | [M04 移窗](assets/papers/M04.png) · [M14 稀疏选择](assets/papers/M14.png) |
| [动机与对比](references/overview.md#动机与对比) · 新方法解决了什么问题？ | 用同一个输入对齐原方案与新方案，让关键差异直接可见。 | [M01 预测单元](assets/papers/M01.png) · [M06 依赖关系](assets/papers/M06.png) |

E 组是预印本和技术报告。图片打不开时尝试原文对应页或同类原图。始终未见原图时说明实际依据。[结果图](references/results.md)按用户指定的已有数据绘制。画方法图无需补实验或跑分。

## 让图形承担解释

- 图内不放段落，尽量不写完整句子。每个标签只留一个术语、几个词的短语、数值或必要公式。解释移到图注，别把一句话拆成多个小框。
- 从实现画图时，按实际入口和默认配置追踪一次请求。只有方法确实涉及特征计算、张量变换或图结构时，才用相应的网格、层叠矩阵或节点连边。
- 纯文本材料也能画出变化。时间改动对照钟面指针，范围变化叠画边界，措辞影响判断时保留关键片段、否定词和条件。
- 用可编辑图元、路径和连线直接绘制。做无字作品集时，选轮廓有差异的构图并排展示，如[分层架构](assets/system-architecture.svg)、[协作流程](assets/figure-workflow.svg)和[联合分布](assets/distributions.svg)。灰条只标示标签位置。正式论文图保留读者需要的术语和条件。

## 改图与评图

- **局部精修**。先看原图，沿用可编辑源，只改指定部分。核对其余内容、步骤顺序和连线含义。图与方法有冲突时单独指出。
- **只评图**。指出具体位置、可能的误读和改法，保留原文件。
- **只找参考**。给出原图或直达链接，注明论文名、图号和每张图值得借鉴的画法。有限定时核对发表时间或奖项。

## 校样与交付

缩到论文栏宽，遮住标签，检查主关系是否仍然可见。系统图能否分清组件和资源归属？流程图能否找到关键变化和终点？交互图能否看出谁收到反馈？若只剩一排相似的框，回到[关键操作](references/diagram-review.md#把关键操作画出来)重画。再沿实际路径核对连线，删去图形已经表达的文字。

沿用项目源格式。新图可选 SVG、draw.io 或原生幻灯片。按含义分组，保留文字、连线和公式源。按[出图校样](references/diagram-review.md#出图校样)打开实际导出件，核对文字、公式、箭头和裁边，改完再看。

投稿图默认交付可编辑源、矢量 PDF、预览和图注。参考论文、图号、借鉴点及未能验证的项目在图外简述。
