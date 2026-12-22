# 方法总览图

## 方法流程图怎么构图

先画出一个具体输入在方法中经历的变化，再决定哪些步骤需要显式画出。在技能目录运行 `python3 scripts/figures.py M11 M12 M13 M14 M15` 可并排查看五张方法流程图。

| 要表达的关系 | 先看 | 版面安排与检查 |
| --- | --- | --- |
| 串行处理和精修 | M13 OBSD | 把输入、中间产物、最终产物放在同一基线上。只给变换区域铺浅底，核对第二阶段实际读入的内容。 |
| 同一次执行的并行分支 | M14 Native Sparse Attention | 从同一输入分叉，分支输出在共同接口汇合。并排放各分支得到的局部表示，检查能否与分支一一对应。 |
| 多个互斥的流程方案 | M15 Image Transcreation | 一行一种方案，输入只画一次。共享操作对齐，替换点单独强调，每行在自己的输出处结束。 |
| 正向执行与反向反馈 | M12 3D Gaussian Splatting | 先画单向主线，再用预留空白画回路，给返回的东西命名。图中梯度只适用于有该机制的方法。 |
| 多角色、工具和停止条件 | M11 NLI4VolVis | 一次性的准备放左边，高频交互集中在右边，外围留给工具。写出谁在什么条件下继续或结束。 |
| 校验失败后回退 | M03 BrickGPT | 选一次失败，画清被否决的对象、恢复到的状态和重新进入主线的位置。 |

**试排方法。** 先用黑白画出最短成功路径。选一个有代表性的输入，展示它在核心操作前后的实际形态，例如“待核句 → 证据与判断 → 修订句”。分支、重试或复核只在确实存在时加入。在两列对照中沿相同坐标找变化，在迭代图中逐条找返回对象和退出条件。读者需频繁跳过大片说明时，将解释移入图注。

## 首页和机制总览

用“给定什么 → 哪个关键操作改变了什么 → 得到什么”概括方法。找到可以贯穿始终的同一个对象，用可见的状态变化承担解释。先确定贡献，再决定画几个面板。

- **解释改动**。M01 对比操作粒度，M02 锁定共同部分，M04 固定底图只移动边界，M06 对齐不同方案的共同终点。基线与新法保留同一输入、术语、尺度和读图方向。
- **解释机制**。M03 把一次失败与纠正放进过程，M09 展示跨阶段传递的表示，M10 展示如何从观测关系得到图结构。用标记追踪同一项事实，箭头旁保留改变状态的操作。必要时分开搜索与独立验证，指出反馈能到达哪里。
- **首页首图**。M05 放大最重要的产物，M07 展开任务范围，M08 以同一对象的输入和输出包围中间步骤。选择能解释贡献的最小实例，细节另放架构图。

盖住图注后，能否指出原来的困难、关键变化和产物？删一块后仍不影响回答，就把它移到图注或局部图。概念示例、拟议实验与实测观察须能区分。设计示意里的箭头不表示已经测得收益。

方法涉及多轮改动时，可对照[近期智能体图例](agent-systems.md)。看 E01 如何分开一轮操作与多轮历史，E02 如何把长流程折回搜索树，E03 和 E04 如何用不同篇幅讲同一个方法。

## 原图索引

方法改变了哪一步？ 按编号查看原图，或直接访问论文链接。页码从 PDF 首页起算。获奖依据见各条会议链接。

### M11　主线、工具与智能体回路

[NLI4VolVis 图 2 · PDF 第 3 页](https://arxiv.org/pdf/2507.12621v1#page=3) · [IEEE VIS 2025 Best Paper](https://ieeevis.org/year/2025/info/awards/best-paper-awards)

左侧把同一个对象分解再组合，右侧三个智能体围成内环。工具沿底边排开，橙色外环连接实际调用与返回。适合长流程。用横向主线表示对象的变化，把频繁交互收在发生的位置。保留停止条件，减少环内文字。

### M12　用两条反向路径解释优化

[3D Gaussian Splatting 图 2 · PDF 第 5 页](https://arxiv.org/pdf/2308.04079v1#page=5) · [SIGGRAPH 2023 Best Paper](https://s2023.siggraph.org/siggraph-2023-conference-commemorates-50-years-of-innovations-with-growth-in-contributed-works-and-in-person-attendees/index.html)

黑色箭头沿水平方向送出图像，蓝色箭头反向传递梯度。上下两条弧线共用中间对象，回路只占画面中段。先画一条可独立读通的前向路径，再补回传。借用到软件图时，明确返回的是评审意见、状态还是控制信号。

### M13　让初稿和定稿同时可见

[OBSD 图 2 · PDF 第 4 页](https://aclanthology.org/2024.acl-long.831.pdf#page=4) · [ACL 2024 Best Paper](https://2024.aclweb.org/program/best_papers/)

同一个字的输入、初译、精修结果沿一条基线排列。两块浅色区域只包住变换过程，中间结果留在两者之间。适合生成后复核。把可供检查的中间产物画在阶段交界处，让读者看清第二阶段接手时还缺什么。

### M14　三种操作与三张对应图

[Native Sparse Attention 图 2 · PDF 第 3 页](https://aclanthology.org/2025.acl-long.1126.pdf#page=3) · [ACL 2025 Best Paper](https://2025.aclweb.org/program/awards/)

左侧将同一序列送入压缩、选择和滑窗三条路径，再汇合成输出。右侧三张等宽矩阵揭示各路径实际覆盖的范围。并行流程除了标名字，还可以画每条路径保留了哪些对象。用固定位置或编号把分支与右侧证据逐一配对。

### M15　同一个输入，三种处理路线

[Image Transcreation 图 2 · PDF 第 3 页](https://aclanthology.org/2024.emnlp-main.573.pdf#page=3) · [EMNLP 2024 Best Paper](https://2024.emnlp.org/program/best_papers/)

同一张照片向右分出三行。第二、三行共享改写后的描述，随后分别编辑或检索，输出在最右列对齐。比较互斥方案时分行排布，固定共享步骤的列位置，变化从哪一列开始就在那里强调。各行独立结束，避免画成串行。

### M01　让预测单位自己说明变化

[VAR 图 2 · PDF 第 2 页](https://arxiv.org/pdf/2404.02905v2#page=2) · [NeurIPS 2024 Best Paper](https://blog.neurips.cc/2024/12/10/announcing-the-neurips-2024-best-paper-awards/)

左侧将文字和图像的逐项预测上下排列，右侧放大由粗到细的图像序列。同一只鸟贯穿两种视觉方案。解释新方法改变了什么操作时，固定输入对象，改变图中最小处理单元的形状或排列。

### M02　只给新增机制着色

[ControlNet 图 2 · PDF 第 3 页](https://arxiv.org/pdf/2302.05543v3#page=3) · [ICCV 2023 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

左右保留同一个模块和输入位置。右侧多出的条件支路用蓝色虚线收拢，锁符号标出保留部分。局部改动优先画一对最小示例。读者应能指出新增信号从哪里来、在哪里改变原输出。

### M03　用一次失败讲清回退

[BrickGPT 图 3 · PDF 第 4 页](https://openaccess.thecvf.com/content/ICCV2025/papers/Pun_Generating_Physically_Stable_and_Buildable_Brick_Structures_from_Text_ICCV_2025_paper.pdf#page=4) · [ICCV 2025 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

上排解释对象如何表示和学习，下排按时间展开一次生成。碰撞、重采样与回退都落在具体步骤上。只有错误会改变下一步动作时，才把失败画进主线。用一个可追踪对象说明触发条件、回退范围和停止判据。

### M04　让相邻状态解释操作

[Swin Transformer 图 2 · PDF 第 2 页](https://arxiv.org/pdf/2103.14030v2#page=2) · [ICCV 2021 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

同一底图上只移动窗口边界。左右相邻两层和一根箭头就能说明跨窗口交互从何而来。当贡献是重排、移位或重新分组时，保持对象位置不动，突出边界或归属关系的变化。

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
