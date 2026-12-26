# 方法总览图

首页首图让读者先看到方法能做什么。方法章节展开最难复现的那一步。以 VGGT 为例，M05 用输入和重建产物展示能力，[A01](architecture.md) 才展开全局与逐帧计算。选一张图要回答的问题，其余内容可放到下一张。

## 选一个能穿过关键操作的对象

解释新机制时，选一个在操作前后有可见差异的对象。M13 中，甲骨文字形先被释读，再经过精修。中间字形留在两个步骤之间，读者可以直接看到第二步接手了什么。画文本流程可保留有变化的一行，画张量流程可保留一个局部切片。示例沿用作者材料，构造的例子标明示意。

| 要解释的关系 | 可借鉴的画法 | 参考 |
| --- | --- | --- |
| 串行处理与精修 | 中间产物就是下一步的输入。需要复用原始输入时，补上对应支路。 | M13 |
| 协作与互斥 | 同次执行的分支画出实际依赖，互斥方案对齐分歧位置。 | M14、M15 |
| 反馈与回退 | 标明返回的是梯度、意见还是上一步的状态，分别接到接收方。 | M12、M03 |
| 角色与工具 | 一次准备与频繁交互分区。工具靠近调用者，标出结束条件。 | M11、[智能体系统](agent-systems.md) |
| 前后改动 | 固定背景、接口或终点，只改变操作粒度、边界或新增路径。 | M01、M02、M04、M06 |
| 表示变化 | 沿同一标记追踪跨阶段表示或从观测建立的连接。 | M09、M10 |
| 首图展示 | 放大核心产物、展示输入范围，或围绕一个对象组织输入和输出。 | M05、M07、M08 |

若图中读到的只有模块名，试着[把关键操作画出来](diagram-review.md#把关键操作画出来)。

## 原图索引

页码从 PDF 首页起算，会议链接指向获奖公告。[按构图问题查找原图](index.md)

### M11　主线、工具与智能体回路

[NLI4VolVis 图 2 · PDF 第 3 页](https://arxiv.org/pdf/2507.12621v1#page=3) · [IEEE VIS 2025 Best Paper](https://ieeevis.org/year/2025/info/awards/best-paper-awards)

左侧把同一个对象分解再组合，右侧三个智能体围成内环。工具沿底边排开，橙色外环连接实际调用与返回。适合长流程。用横向主线表示对象的变化，把频繁交互收在发生的位置。保留停止条件，减少环内文字。

### M12　用两条反向路径解释优化

[3D Gaussian Splatting 图 2 · PDF 第 5 页](https://arxiv.org/pdf/2308.04079v1#page=5) · [SIGGRAPH 2023 Best Paper](https://s2023.siggraph.org/siggraph-2023-conference-commemorates-50-years-of-innovations-with-growth-in-contributed-works-and-in-person-attendees/index.html)

黑色箭头沿水平方向送出图像，蓝色箭头反向传递梯度。上下两条弧线共用中间对象，回路只占画面中段。先画一条可独立读通的前向路径，再补回传。借用到软件图时，明确返回的是评审意见、状态还是控制信号。

### M13　对齐原始字形、初步释读和精修结果

[OBSD 图 2 · PDF 第 4 页](https://aclanthology.org/2024.acl-long.831.pdf#page=4) · [ACL 2024 Best Paper](https://2024.aclweb.org/program/best_papers/)

甲骨文字形、初步释读的字形和精修结果沿同一条基线排列。两个扩散过程分别用浅绿和浅蓝分组，中间字形留在两组之间。适合生成后复核。把可供检查的中间产物画在阶段交界处，让读者看清第二阶段接手时还缺什么。

### M14　三种操作与三张对应图

[Native Sparse Attention 图 2 · PDF 第 3 页](https://aclanthology.org/2025.acl-long.1126.pdf#page=3) · [ACL 2025 Best Paper](https://2025.aclweb.org/program/awards/)

压缩、选择和滑窗三路结果汇合成一个输出。虚线从压缩注意力分数指向选块操作，右侧三张掩码分别显示各路覆盖的位置。把每条分支保留的对象画出来。若一条分支的结果参与另一条分支的选择，标出这条依赖。

### M15　同一个输入，三种处理路线

[Image Transcreation 图 2 · PDF 第 3 页](https://aclanthology.org/2024.emnlp-main.573.pdf#page=3) · [EMNLP 2024 Best Paper](https://2024.emnlp.org/program/best_papers/)

同一张照片向右分出三行。第二、三行共享改写后的描述，随后分别编辑或检索，输出在最右列对齐。比较互斥方案时分行排布，固定共享步骤的列位置，变化从哪一列开始就在那里强调。各行独立结束，避免画成串行。

### M01　让预测单位自己说明变化

[VAR 图 2 · PDF 第 2 页](https://arxiv.org/pdf/2404.02905v2#page=2) · [NeurIPS 2024 Best Paper](https://blog.neurips.cc/2024/12/10/announcing-the-neurips-2024-best-paper-awards/)

左侧将文字和图像的逐项预测上下排列，右侧放大由粗到细的图像序列。同一只鸟贯穿两种视觉方案。解释新方法改变了什么操作时，固定输入对象，改变图中最小处理单元的形状或排列。

### M02　只给新增机制着色

[ControlNet 图 2 · PDF 第 3 页](https://arxiv.org/pdf/2302.05543v3#page=3) · [ICCV 2023 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

左右两图的原模块位置相同。右图的锁标出冻结部分，蓝色虚线圈出可训练支路。两个加号标明条件信号在哪里进入、支路结果在哪里加回。对齐共同接口，用强调色跟踪新增信号。只在确实相加的位置画加号。

### M03　用一次失败讲清回退

[BrickGPT 图 3 · PDF 第 4 页](https://openaccess.thecvf.com/content/ICCV2025/papers/Pun_Generating_Physically_Stable_and_Buildable_Brick_Structures_from_Text_ICCV_2025_paper.pdf#page=4) · [ICCV 2025 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

上排解释对象如何表示和学习，下排按时间展开一次生成。碰撞、重采样与回退都落在具体步骤上。只有错误会改变下一步动作时，才把失败画进主线。用一个可追踪对象说明触发条件、回退范围和停止判据。

### M04　让相邻状态解释操作

[Swin Transformer 图 2 · PDF 第 2 页](https://arxiv.org/pdf/2103.14030v2#page=2) · [ICCV 2021 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

同一底图上只移动窗口边界。左右相邻两层和一根箭头就能说明跨窗口交互从何而来。重新分组时让对象留在原位，移动边界。重排时固定名次，连线跟踪同一对象。

### M05　用一个主场景展示能力

[VGGT 图 1 · PDF 第 1 页](https://openaccess.thecvf.com/content/CVPR2025/papers/Wang_VGGT_Visual_Geometry_Grounded_Transformer_CVPR_2025_paper.pdf#page=1) · [CVPR 2025 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

左侧是一组输入视角，中间把重建场景放大，右侧用虚线对准不同输出和相机位置。适合论文首页。挑能同时解释输入、核心产物和用途的案例，最重要的产物占据最大面积。

### M06　并排展示不同的组织方式

[UniAD 图 1 · PDF 第 1 页](https://openaccess.thecvf.com/content/CVPR2023/papers/Hu_Planning-Oriented_Autonomous_Driving_CVPR_2023_paper.pdf#page=1) · [CVPR 2023 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

同一套符号从单任务、多任务过渡到三种端到端设计。规划器位置保持稳定，新增依赖用颜色标出。介绍方法家族时，保持共同端点与组件名，把篇幅留给连接方式的变化。分类结构不暗示性能排序。

### M07　从多种输入展开任务范围

[VideoPoet 图 1 · PDF 第 2 页](https://arxiv.org/pdf/2312.14125v4#page=2) · [ICML 2024 Best Paper](https://icml.cc/virtual/2024/awards_detail)

左侧不同输入汇入同一个模型，右侧按任务向外展开。最右侧把多样样例集中排布。适合展示一套方法覆盖多种任务。按任务分组示例，避免汇入同一模型的连线暗示所有输入都必须同时提供。

### M08　让中间对象替代流程标签

[Mask R-CNN 图 1 · PDF 第 1 页](https://arxiv.org/pdf/1703.06870v3#page=1) · [ICCV 2017 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

首尾是同一幅图，中间只画区域、对齐和分支。读者沿着同一个目标就能找到新增的分割输出。当输入到输出可以逐项对应时，展示关键中间对象，省去对理解转换没有帮助的执行细节。

### M09　分阶段展示共享表示

[VAR 图 4 · PDF 第 5 页](https://arxiv.org/pdf/2404.02905v2#page=5) · [NeurIPS 2024 Best Paper](https://blog.neurips.cc/2024/12/10/announcing-the-neurips-2024-best-paper-awards/)

竖虚线分开两次训练。左侧解释多尺度表示怎样得到，右侧展示这些表示怎样变成下一阶段的预测单元。先画清阶段间传递的对象，再补充各自的动作。两边保留相同层级、顺序与标识。

### M10　从观测关系到结构化输出

[Taskonomy 图 2 · PDF 第 3 页](https://arxiv.org/pdf/1804.08328v2#page=3) · [CVPR 2018 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

前两步保持任务与样例的位置，再把关系压缩成矩阵，最后展示由矩阵求出的任务图。适合解释如何从多次比较中建立关系图。为最终边注明筛选依据，别把统计关联误画成执行顺序。
