# 架构图

从最终产物倒推。若去掉一个模块，哪份输入会消失，哪处状态会不同？把这些依赖放在主图。配置文件、工具列表和进程名只在解释接口或权限时展开。依次出现的两步未必传递数据，连线前指明传递的对象。

## 从实现到图源

先看实际入口和默认配置。运行时动态选用的工具放在调用者附近，标出启用条件。区分当前版本和设计稿。同一张图需要两者时，明确标出哪部分尚未启用。若方法与实现不一致，按用户要求的版本画，说明影响理解的差异。

| 代码里的关系 | 放到图里 | 参考 |
| --- | --- | --- |
| 多路输入共同驱动一次计算 | 把各自的产物接到共同的计算位置，端口对准各路对象。 | A01、A02、A08 |
| 固定主干接入可训练支路 | 两边各层对齐，标出固定部分和实际接入点。 | A05 |
| 一次计算的产物被多次读取 | 让固定输入跨越各轮，区分每轮都会改写的状态。跨层复用可沿外侧接回。 | A03、A09 |
| 局部机制影响整体走向 | 在总图保留接口，在局部展开内部结构。两种实现可固定端点再对照。 | A04、A10 |
| 同一对象跨表示传递 | 让时间、位置、词元或来源始终对得上。 | A06、A07 |

## 共享参数与跨阶段回退

[![两张影像分别编码，拼接误差过大时从匹配开始重试](../assets/stitching.svg)](../assets/stitching.svg)

这张原创拼接示意图把同一个编码器的两次调用上下对齐。两幅影像各自产生特征，直到匹配时才交换信息。上方的细线说明拼接仍要用两张原图。中间两组匹配点位置相同，剔除外点后，方形点和交叉虚线一起消失。

沿底部回线读一次失败。重叠区域的误差超限时，放宽窗口，从匹配开始重试一次。特征不用重算。重试仍失败时走右侧出口，不输出全景。对照[报告审阅示例](diagram-review.md#一份报告的五个阶段)，两张图的重试范围不同，箭头都落在实际重新执行的位置。

## 跨组件权限

跨进程时在边界两侧确认谁发请求、谁返回结果、谁有权改变共享状态。调用图与数据流图的箭头可能相反，用动词区分。若只读审核器指出问题，修订由执行器完成，回到执行器的线上写“意见”，把写回动作留给执行器。另见[多角色协作](agent-systems.md)的 E05–E08 和[线条与边框](diagram-review.md#线条与边框)。

## 原图索引

页码从 PDF 首页起算，会议链接指向获奖公告。[按构图问题查找原图](index.md)

### A01　多路输入，共享主干

[VGGT 图 2 · PDF 第 3 页](https://openaccess.thecvf.com/content/CVPR2025/papers/Wang_VGGT_Visual_Geometry_Grounded_Transformer_CVPR_2025_paper.pdf#page=3) · [CVPR 2025 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

三路图像各有一种颜色。一个长框覆盖全部帧，三个短框各覆盖一帧，外层虚线标出两种注意力一起重复的范围。用位置和颜色跟踪同一来源，给重复范围标次数。保留能解释运算范围的边界。

### A02　沿决策方向组织依赖

[UniAD 图 2 · PDF 第 3 页](https://openaccess.thecvf.com/content/CVPR2023/papers/Hu_Planning-Oriented_Autonomous_Driving_CVPR_2023_paper.pdf#page=3) · [CVPR 2023 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

底部括线把连续流程分成四段。末端规划器用单独的颜色标出，辅助输入沿主轴上下接入。先放终点，再沿依赖倒推必经组件。用底部刻度分阶段，可以少画一层大框。

### A03　把迭代沿时间展开

[RAFT 图 1 · PDF 第 2 页](https://arxiv.org/pdf/2003.12039v3#page=2) · [ECCV 2020 Best Paper](https://www.thecvf.com/?page_id=413#ECCVBest)

顶部特征只计算一次，下方把更新过程展开成几步。横向状态线和逐步输入各走一条通道。区分每轮更新的状态与全程复用的资源。省略中间轮次时，在相邻两步间注明重复条件。

### A04　全局结构与局部放大

[Swin Transformer 图 3 · PDF 第 4 页](https://arxiv.org/pdf/2103.14030v2#page=4) · [ICCV 2021 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

左侧按尺度压缩四个阶段，右侧放大相邻的两个模块。总览与细节共享名称和边界形状。总图只保留接口、重复次数和关键变化。局部拆解对准一个真实模块，避免被看成新的阶段。

### A05　固定主干与可变支路

[ControlNet 图 3 · PDF 第 4 页](https://arxiv.org/pdf/2302.05543v3#page=4) · [ICCV 2023 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

灰色主干保留原有层级，蓝色支路逐层对齐。锁符号与连线落点分别说明哪些组件固定、哪里注入信息。适合展示插件或局部替换。线要落到被改变的接口，别让回传看起来像整条流程都被更新。

### A06　问题和场景对准同一输出

[D4RT 图 2 · PDF 第 2 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_Efficiently_Reconstructing_Dynamic_Scenes_One_D4RT_at_a_Time_CVPR_2026_paper.pdf#page=2) · [CVPR 2026 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

视频中的点、问题中的参数和输出轨迹用同色标记相连。编码和解码装置退到中间，让人一眼看清请求的含义。当一条指令引用多个对象时，在输入和输出同时标出对应位置。保留能解释一次查询的最少字段。

### A07　用同一条序列对齐多种输入

[VideoPoet 图 2 · PDF 第 3 页](https://arxiv.org/pdf/2312.14125v4#page=3) · [ICML 2024 Best Paper](https://icml.cc/virtual/2024/awards_detail)

上方用色带划分已知条件和生成区。中间横排符号，底下的文字、图像和声音都对准自己的位置。需要说明统一接口如何接收异构数据时，按位置布置转换器，保留输入和输出的方向差异。

### A08　两路编码，一处汇合

[Genie 图 3 · PDF 第 4 页](https://arxiv.org/pdf/2402.15391v1#page=4) · [ICML 2024 Best Paper](https://icml.cc/virtual/2024/awards_detail)

一叠输入分成上下两路，蓝色和黄色沿用到各自的中间表示。汇合后只剩一个橙色模块。当两路来自同一输入时，先把分叉点画清。模块旁直接放它产出的对象，减少读者往返查图例。

### A09　跨层复用的弧线

[DenseNet 图 1 · PDF 第 1 页](https://openaccess.thecvf.com/content_cvpr_2017/papers/Huang_Densely_Connected_Convolutional_CVPR_2017_paper.pdf#page=1) · [CVPR 2017 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

主轴沿对角线前进。跨层连接从下方绕过，颜色和来源层保持一致，远近依赖一眼可分。适合少量节点之间的密集复用关系。若线束已经遮住端点，改画局部例子或配一张邻接矩阵。

### A10　固定接口，比较内部实现

[ResNet 图 5 · PDF 第 6 页](https://openaccess.thecvf.com/content_cvpr_2016/papers/He_Deep_Residual_Learning_CVPR_2016_paper.pdf#page=6) · [CVPR 2016 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

两个模块并列，输入、输出与旁路的语法完全一致。宽度标注和内部层数直接暴露差异。适合对照原模块与替换件。先对齐相同接口，再分配内部空间，黑白打印也能读懂。
