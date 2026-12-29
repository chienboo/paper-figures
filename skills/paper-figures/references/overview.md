# 方法总览与任务流程

Overview 可以概括整个框架，也可以聚焦一项创新。先确定读者看完图要能复述的关系。比如 VGGT 的[图 1](../assets/papers/M05.png)并列展示输入视角和重建场景，[图 2](../assets/papers/A01.png)展示架构全貌。首图也可以直接画出方法，见 [Mask R-CNN 图 1](../assets/papers/M08.png)。

## 任务流程

选一个有代表性的输入，沿一次真实执行画出它怎样变化。分支前画清共享的产物，并行分支在实际接收结果的位置汇合。互斥路径各自收尾。若出现重试，把回线接到第一个需要重做的动作。

[![草稿在中央，沿环形箭头依次规划、编辑、检查和归档，四角展开各步的产物](../assets/figure-workflow.svg)](../assets/figure-workflow.svg)

上图把共享草稿固定在中央。顺时针读一轮，再去四角看任务拆分、局部改动、逐项检查和版本分支。若要讲清由哪些服务完成这些操作，可用[系统架构](architecture.md#系统架构)来组织画面。

## 动机与对比

固定同一个输入、端点或背景，在相同位置展示差异。[M01](../assets/papers/M01.png) 改变每步预测的单元，[M06](../assets/papers/M06.png) 改变任务之间的连接。介绍一种方案解决的困难时，让原方案中受限的位置与新操作相互对应。若只掌握结构差异，画清差异即可。

## 让读者在结果中认出输入

[![两幅航拍示意图中的三对地标，在拼接后的全景中各出现一次](../assets/stitching-overview.svg)](../assets/stitching-overview.svg)

两幅图在河道附近重叠。左边把三对地标上下对齐，右边放大全景，让读者沿公路找到同一座桥。上、下两条括线标出每幅图覆盖的范围。要解释如何剔除误匹配，再看同一方法的[匹配与回退流程](architecture.md#共享参数与跨阶段回退)。

## 让中间产物解释操作

从作者材料里选一个能显出关键差异的例子。M13 把初步释读的字形放在原字和精修结果之间，读者能直接看到第二步修了哪一笔。画文本流程时只保留被改写的关键词，画张量时截取受操作影响的一块。自行构造的例子标明示意。

| 要解释的关系 | 可借鉴的画法 | 参考 |
| --- | --- | --- |
| 串行处理与精修 | 中间产物就是下一步的输入。需要复用原始输入时，补上对应支路。 | M13 |
| 协作与互斥 | 同次执行的分支画出实际依赖，互斥方案对齐分歧位置。 | M14、M15 |
| 反馈与回退 | 标明返回的是梯度、意见还是上一步的状态，分别接到接收方。 | M12、M03 |
| 角色与工具 | 一次准备与频繁交互分区。工具靠近调用者，标出结束条件。 | M11、[智能体系统](agent-systems.md) |
| 前后改动 | 固定背景、接口或终点，只改变操作粒度、边界或新增路径。 | M01、M02、M04、M06 |
| 表示变化 | 沿同一标记追踪跨阶段表示或从观测建立的连接。 | M09、M10 |
| 首图展示 | 放大核心产物、展示输入范围，或围绕一个对象组织输入和输出。 | M05、M07、M08 |

## 画出一轮更新

看 [M11 · NLI4VolVis 图 2](../assets/papers/M11.png) 右侧的交互环。沿一次请求区分意图解析、工具调用和用户反馈。工具靠近调用者，返回线落在实际接收结果的地方。若有跨轮状态，把前后两次状态放在同一参照系里，只突出变化的部分。

## 原图索引

页码从 PDF 首页起算，会议链接指向获奖公告。[按构图问题查找原图](index.md)

### M11　主线、工具与智能体回路

[随包原图](../assets/papers/M11.png) · [NLI4VolVis 图 2 · PDF 第 3 页](https://arxiv.org/pdf/2507.12621v1#page=3) · [IEEE VIS 2025 Best Paper](https://ieeevis.org/year/2025/info/awards/best-paper-awards)

左侧把同一个对象分解再组合，右侧三个智能体围成内环。工具沿底边排开，橙色外环连接实际调用与返回。适合长流程。用横向主线表示对象的变化，把频繁交互收在发生的位置。保留停止条件，减少环内文字。

### M12　用两条反向路径解释优化

[随包原图](../assets/papers/M12.png) · [3D Gaussian Splatting 图 2 · PDF 第 5 页](https://arxiv.org/pdf/2308.04079v1#page=5) · [SIGGRAPH 2023 Best Paper](https://s2023.siggraph.org/siggraph-2023-conference-commemorates-50-years-of-innovations-with-growth-in-contributed-works-and-in-person-attendees/index.html)

黑色箭头沿水平方向送出图像，蓝色箭头反向传递梯度。上下两条弧线共用中间对象，回路只占画面中段。先画一条可独立读通的前向路径，再补回传。借用到软件图时，明确返回的是评审意见、状态还是控制信号。

### M13　对齐原始字形、初步释读和精修结果

[随包原图](../assets/papers/M13.png) · [OBSD 图 2 · PDF 第 4 页](https://aclanthology.org/2024.acl-long.831.pdf#page=4) · [ACL 2024 Best Paper](https://2024.aclweb.org/program/best_papers/)

甲骨文字形、初步释读的字形和精修结果沿同一条基线排列。两个扩散过程分别用浅绿和浅蓝分组，中间字形留在两组之间。适合生成后复核。把可供检查的中间产物画在阶段交界处，让读者看清第二阶段接手时还缺什么。

### M14　三种操作与三张对应图

[随包原图](../assets/papers/M14.png) · [Native Sparse Attention 图 2 · PDF 第 3 页](https://aclanthology.org/2025.acl-long.1126.pdf#page=3) · [ACL 2025 Best Paper](https://2025.aclweb.org/program/awards/)

压缩、选择和滑窗三路结果汇合成一个输出。虚线从压缩注意力分数指向选块操作，右侧三张掩码分别显示各路覆盖的位置。把每条分支保留的对象画出来。若一条分支的结果参与另一条分支的选择，标出这条依赖。

### M15　同一个输入，三种处理路线

[随包原图](../assets/papers/M15.png) · [Image Transcreation 图 2 · PDF 第 3 页](https://aclanthology.org/2024.emnlp-main.573.pdf#page=3) · [EMNLP 2024 Best Paper](https://2024.emnlp.org/program/best_papers/)

同一张照片向右分出三行。第二、三行共享改写后的描述，随后分别编辑或检索，输出在最右列对齐。比较互斥方案时分行排布，固定共享步骤的列位置，变化从哪一列开始就在那里强调。各行独立结束，避免画成串行。

### M01　让预测单位自己说明变化

[随包原图](../assets/papers/M01.png) · [VAR 图 2 · PDF 第 2 页](https://arxiv.org/pdf/2404.02905v2#page=2) · [NeurIPS 2024 Best Paper](https://blog.neurips.cc/2024/12/10/announcing-the-neurips-2024-best-paper-awards/)

左侧将文字和图像的逐项预测上下排列，右侧放大由粗到细的图像序列。同一只鸟贯穿两种视觉方案。解释新方法改变了什么操作时，固定输入对象，改变图中最小处理单元的形状或排列。

### M02　只给新增机制着色

[随包原图](../assets/papers/M02.png) · [ControlNet 图 2 · PDF 第 3 页](https://arxiv.org/pdf/2302.05543v3#page=3) · [ICCV 2023 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

左右两图的原模块位置相同。右图的锁标出冻结部分，蓝色虚线圈出可训练支路。两个加号标明条件信号在哪里进入、支路结果在哪里加回。对齐共同接口，用强调色跟踪新增信号。只在确实相加的位置画加号。

### M03　用一次失败讲清回退

[随包原图](../assets/papers/M03.png) · [BrickGPT 图 3 · PDF 第 4 页](https://openaccess.thecvf.com/content/ICCV2025/papers/Pun_Generating_Physically_Stable_and_Buildable_Brick_Structures_from_Text_ICCV_2025_paper.pdf#page=4) · [ICCV 2025 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

上排解释对象如何表示和学习，下排按时间展开一次生成。碰撞、重采样与回退都落在具体步骤上。只有错误会改变下一步动作时，才把失败画进主线。用一个可追踪对象说明触发条件、回退范围和停止判据。

### M04　让相邻状态解释操作

[随包原图](../assets/papers/M04.png) · [Swin Transformer 图 2 · PDF 第 2 页](https://arxiv.org/pdf/2103.14030v2#page=2) · [ICCV 2021 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

同一底图上只移动窗口边界。左右相邻两层和一根箭头就能说明跨窗口交互从何而来。重新分组时让对象留在原位，移动边界。重排时固定名次，连线跟踪同一对象。

### M05　用一个主场景展示能力

[随包原图](../assets/papers/M05.png) · [VGGT 图 1 · PDF 第 1 页](https://openaccess.thecvf.com/content/CVPR2025/papers/Wang_VGGT_Visual_Geometry_Grounded_Transformer_CVPR_2025_paper.pdf#page=1) · [CVPR 2025 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

左侧是一组输入视角，中间把重建场景放大，右侧用虚线对准不同输出和相机位置。适合论文首页。挑能同时解释输入、核心产物和用途的案例，最重要的产物占据最大面积。

### M06　并排展示不同的组织方式

[随包原图](../assets/papers/M06.png) · [UniAD 图 1 · PDF 第 1 页](https://openaccess.thecvf.com/content/CVPR2023/papers/Hu_Planning-Oriented_Autonomous_Driving_CVPR_2023_paper.pdf#page=1) · [CVPR 2023 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

同一套符号从单任务、多任务过渡到三种端到端设计。规划器位置保持稳定，新增依赖用颜色标出。介绍方法家族时，保持共同端点与组件名，把篇幅留给连接方式的变化。分类结构不暗示性能排序。

### M07　从多种输入展开任务范围

[随包原图](../assets/papers/M07.png) · [VideoPoet 图 1 · PDF 第 2 页](https://arxiv.org/pdf/2312.14125v4#page=2) · [ICML 2024 Best Paper](https://icml.cc/virtual/2024/awards_detail)

左侧不同输入汇入同一个模型，右侧按任务向外展开。最右侧把多样样例集中排布。适合展示一套方法覆盖多种任务。按任务分组示例，避免汇入同一模型的连线暗示所有输入都必须同时提供。

### M08　让中间对象替代流程标签

[随包原图](../assets/papers/M08.png) · [Mask R-CNN 图 1 · PDF 第 1 页](https://arxiv.org/pdf/1703.06870v3#page=1) · [ICCV 2017 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

首尾是同一幅图，中间只画区域、对齐和分支。读者沿着同一个目标就能找到新增的分割输出。当输入到输出可以逐项对应时，展示关键中间对象，省去对理解转换没有帮助的执行细节。

### M09　分阶段展示共享表示

[随包原图](../assets/papers/M09.png) · [VAR 图 4 · PDF 第 5 页](https://arxiv.org/pdf/2404.02905v2#page=5) · [NeurIPS 2024 Best Paper](https://blog.neurips.cc/2024/12/10/announcing-the-neurips-2024-best-paper-awards/)

竖虚线分开两次训练。左侧解释多尺度表示怎样得到，右侧展示这些表示怎样变成下一阶段的预测单元。先画清阶段间传递的对象，再补充各自的动作。两边保留相同层级、顺序与标识。

### M10　从观测关系到结构化输出

[随包原图](../assets/papers/M10.png) · [Taskonomy 图 2 · PDF 第 3 页](https://arxiv.org/pdf/1804.08328v2#page=3) · [CVPR 2018 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

前两步保持任务与样例的位置，再把关系压缩成矩阵，最后展示由矩阵求出的任务图。适合解释如何从多次比较中建立关系图。为最终边注明筛选依据，别把统计关联误画成执行顺序。
