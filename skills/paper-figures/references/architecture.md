# 系统架构与模型结构

先判断读者要追踪的是一次跨组件调用，还是一份表示经过的计算。一个系统里可以有多个模型。只有模型内部的计算影响论文贡献时，才在它的接口旁展开。

## 系统架构

把客户端、服务、工具与共享资源放到各自的边界里。看 [M11 的工具调用](../assets/papers/M11.png) 和 [E06 的共享资源](../assets/papers/E06.png)。同一个组件被调用多次时，固定它的位置。跨边界的箭头应能说清发出方、接收方和传递对象。

[![左侧调度服务向工作节点分发任务，右侧工具参与处理，底部资源由两侧共享](../assets/system-architecture.svg)](../assets/system-architecture.svg)

绿色区域管理任务队列，蓝色区域处理任务并调用工具。两者都使用底部的存储层。沿着返回箭头找接收结果的组件。论文图可在灰条位置标出服务名和必要的读写动作。

从实现画图时先追踪默认入口。只读组件把意见交给有权修改的组件，写回箭头从实际修改者发出。相邻执行的步骤只有在传递数据时才连数据流箭头。区分已经实现和拟议的路径。角色多时看[智能体协作](agent-systems.md)。

## 模型结构

从输出倒推必需的计算。沿同一份输入追踪表示、算子与参数，明确是在拼接、相加、选择还是共享。对照 [A01](../assets/papers/A01.png) 的全局与逐帧计算、[A04](../assets/papers/A04.png) 的局部结构。

| 代码里的关系 | 放到图里 | 参考 |
| --- | --- | --- |
| 多路输入共同驱动一次计算 | 每一路都画出各自的产物，再接到共同使用它们的操作。 | A01、A02、A08 |
| 固定主干接入可训练支路 | 两边各层对齐，标出固定部分和实际接入点。 | A05 |
| 一次计算的产物被多次读取 | 固定特征只画一份，分别连到读取它的各轮。把每轮改写的状态沿另一行展开。 | A03、A09 |
| 局部机制影响整体走向 | 在总图保留接口，在局部展开内部结构。两种实现可固定端点再对照。 | A04、A10 |
| 同一对象跨表示传递 | 让时间、位置、词元或来源始终对得上。 | A06、A07 |

## 共享参数与跨阶段回退

[![两张影像分别编码，拼接误差过大时从匹配开始重试](../assets/stitching.svg)](../assets/stitching.svg)

[任务示意图](overview.md#让读者在结果中认出输入)中的两幅影像在这里各占一行。它们分别经过同一个编码器，直到匹配时才交换信息。沿上方的细线可以看到，拼接时还要读取原图。中间两组局部图保持同一裁切范围，剔除误匹配后，方形点和交叉虚线一起消失，圆点和实线留在原位。

沿底部回线读一次失败。重叠区域的误差超限时，放宽窗口，从匹配开始重试一次。特征不用重算。重试仍失败时走右侧出口，不输出全景。返回位置由箭头说明，线旁只标[重试条件](diagram-review.md#把解释移到图注)。

## 原图索引

页码从 PDF 首页起算，会议链接指向获奖公告。[按构图问题查找原图](index.md)

### A01　多路输入，共享主干

[随包原图](../assets/papers/A01.png) · [VGGT 图 2 · PDF 第 3 页](https://openaccess.thecvf.com/content/CVPR2025/papers/Wang_VGGT_Visual_Geometry_Grounded_Transformer_CVPR_2025_paper.pdf#page=3) · [CVPR 2025 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

三路图像各有一种颜色。一个长框覆盖全部帧，三个短框各覆盖一帧，外层虚线标出两种注意力一起重复的范围。用位置和颜色跟踪同一来源，给重复范围标次数。保留能解释运算范围的边界。

### A02　沿决策方向组织依赖

[随包原图](../assets/papers/A02.png) · [UniAD 图 2 · PDF 第 3 页](https://openaccess.thecvf.com/content/CVPR2023/papers/Hu_Planning-Oriented_Autonomous_Driving_CVPR_2023_paper.pdf#page=3) · [CVPR 2023 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

底部括线把连续流程分成四段。末端规划器用单独的颜色标出，辅助输入沿主轴上下接入。先放终点，再沿依赖倒推必经组件。用底部刻度分阶段，可以少画一层大框。

### A03　把迭代沿时间展开

[随包原图](../assets/papers/A03.png) · [RAFT 图 1 · PDF 第 2 页](https://arxiv.org/pdf/2003.12039v3#page=2) · [ECCV 2020 Best Paper](https://www.thecvf.com/?page_id=413#ECCVBest)

顶部特征只计算一次，下方把更新过程展开成几步。横向状态线和逐步输入各走一条通道。区分每轮更新的状态与全程复用的资源。省略中间轮次时，在相邻两步间注明重复条件。

### A04　全局结构与局部放大

[随包原图](../assets/papers/A04.png) · [Swin Transformer 图 3 · PDF 第 4 页](https://arxiv.org/pdf/2103.14030v2#page=4) · [ICCV 2021 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

左侧按尺度压缩四个阶段，右侧放大相邻的两个模块。总览与细节共享名称和边界形状。总图只保留接口、重复次数和关键变化。局部拆解对准一个真实模块，避免被看成新的阶段。

### A05　固定主干与可变支路

[随包原图](../assets/papers/A05.png) · [ControlNet 图 3 · PDF 第 4 页](https://arxiv.org/pdf/2302.05543v3#page=4) · [ICCV 2023 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

灰色主干保留原有层级，蓝色支路逐层对齐。锁符号与连线落点分别说明哪些组件固定、哪里注入信息。适合展示插件或局部替换。线要落到被改变的接口，别让回传看起来像整条流程都被更新。

### A06　问题和场景对准同一输出

[随包原图](../assets/papers/A06.png) · [D4RT 图 2 · PDF 第 2 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_Efficiently_Reconstructing_Dynamic_Scenes_One_D4RT_at_a_Time_CVPR_2026_paper.pdf#page=2) · [CVPR 2026 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

视频中的点、问题中的参数和输出轨迹用同色标记相连。编码和解码装置退到中间，让人一眼看清请求的含义。当一条指令引用多个对象时，在输入和输出同时标出对应位置。保留能解释一次查询的最少字段。

### A07　用同一条序列对齐多种输入

[随包原图](../assets/papers/A07.png) · [VideoPoet 图 2 · PDF 第 3 页](https://arxiv.org/pdf/2312.14125v4#page=3) · [ICML 2024 Best Paper](https://icml.cc/virtual/2024/awards_detail)

上方用色带划分已知条件和生成区。中间横排符号，底下的文字、图像和声音都对准自己的位置。需要说明统一接口如何接收异构数据时，按位置布置转换器，保留输入和输出的方向差异。

### A08　两路编码，一处汇合

[随包原图](../assets/papers/A08.png) · [Genie 图 3 · PDF 第 4 页](https://arxiv.org/pdf/2402.15391v1#page=4) · [ICML 2024 Best Paper](https://icml.cc/virtual/2024/awards_detail)

一叠输入分成上下两路，蓝色和黄色沿用到各自的中间表示。汇合后只剩一个橙色模块。当两路来自同一输入时，先把分叉点画清。模块旁直接放它产出的对象，减少读者往返查图例。

### A09　跨层复用的弧线

[随包原图](../assets/papers/A09.png) · [DenseNet 图 1 · PDF 第 1 页](https://openaccess.thecvf.com/content_cvpr_2017/papers/Huang_Densely_Connected_Convolutional_CVPR_2017_paper.pdf#page=1) · [CVPR 2017 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

主轴沿对角线前进。跨层连接从下方绕过，颜色和来源层保持一致，远近依赖一眼可分。适合少量节点之间的密集复用关系。若线束已经遮住端点，改画局部例子或配一张邻接矩阵。

### A10　固定接口，比较内部实现

[随包原图](../assets/papers/A10.png) · [ResNet 图 5 · PDF 第 6 页](https://openaccess.thecvf.com/content_cvpr_2016/papers/He_Deep_Residual_Learning_CVPR_2016_paper.pdf#page=6) · [CVPR 2016 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

两个模块并排，输入、输出和旁路的画法一致。对齐共同接口，读者就能直接比较两种实现的宽度与层数。
