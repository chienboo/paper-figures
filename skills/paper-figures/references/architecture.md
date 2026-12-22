# 架构图

先列清组件和边的含义，再选择布局。

- **共享主干**。多输入、多输出看 A01。多个上游共同驱动一次决策看 A02。两路编码汇合看 A08。只把共享组件画一次，端口对准对应的数据。
- **反复执行**。需要比较每轮收到什么时，像 A03 沿时间展开。强调谁有权退回时，沿外侧画一条带触发条件的返回线，标清返回目标和退出条件。区分本次修订与跨任务更新。
- **分层和替换**。总图保留接口，局部放大看 A04。固定主干接入旁路看 A05。对照替换前后内部结构看 A10。跨进程边界写明传递的产物，读取权限和修改权限分开。
- **对象和表示**。A06、A07 用位置与颜色追踪字段。A09 用弧线说明复用。构图复杂时先排最重要的因果链，再把辅助资源放到它们实际被读取的位置。

逐边复核起点、终点、对象与动作。调用、数据流、可选路径有歧义时直接在线旁标动词。不要让颜色同时表示组件归属和执行先后。用一条正常路径和一条适用的异常路径走读成图，确认共享状态、外部评估器与部署边界没有被误连。

大系统可参考[近期智能体图例](agent-systems.md)的 E05–E08。执行和更新如何分层、总图和细节图怎样衔接，可以分别借鉴。

## 原图索引

组件之间怎样传递信息？ 按编号查看原图，或直接访问论文链接。页码从 PDF 首页起算。获奖依据见各条会议链接。

### A01　多路输入，共享主干

[VGGT 图 2 · PDF 第 3 页](https://openaccess.thecvf.com/content/CVPR2025/papers/Wang_VGGT_Visual_Geometry_Grounded_Transformer_CVPR_2025_paper.pdf#page=3) · [CVPR 2025 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

三种颜色从输入一直跟到中间序列。重复计算收在虚线框里，右侧用真实输出区分各个分支。需要追踪同一来源经过合并、拆分后去了哪里时，给来源固定颜色，给操作固定形状。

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
