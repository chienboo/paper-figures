# 实验结果图

按用户指定的比较读取已有表格或记录，用可重跑脚本保留数据到图形的映射。核对单位、指标方向与分母，区分百分比和百分点。缺少数值时说明所需字段，按需提供空版式或绘图代码。

- **两版或多版对照**。同一对象配对看 R02。先验证配对键，保留未配对、无法判断和失败数量。总数不变时分别画修复与新增回归。差值图标出零和正负方向，标清误差条的计算单位、定义和区间水平。
- **迭代、预算与取舍**。R03 展示反转，R05 分开轨迹和汇总，R01 展示两个目标。对齐真实横轴，缺测不跨段连线。均值、尾窗值、最佳值分别命名。跨数量级才考虑对数轴，说明零和负值如何处理。R06 的拟合只在有模型依据时使用。
- **机制与消融**。R04 将修改位置映射到配置。指标方向不同就分面，保持版本顺序与编码。R07 的热图用一致色标，区别缺测、无连接与实测为零。表示绝对量的柱形从零起，若关注相对基线的变化，直接画有符号差值。
- **定性结果**。R08、R10 每行固定输入，横向比较配置或方法。R09 每列固定提示条件，纵向比较架构变体。公平选择案例，说明选取规则，展示有信息的失败或例外。展示局部时保留全局定位。真实敏感材料按项目规则处理。

[联合分布示意图](../assets/distributions.svg)用三组合成样本展示散点和边缘分布。上方曲线沿用横轴，右侧曲线沿用纵轴。每组沿用相同的颜色，点形辅助区分。用于论文时补齐变量名、单位、刻度和组名。

核对输入文件与运行标识。从数据复算至少一个关键点和一个反例或边界点，检查总体与分组、坐标方向、误差条、筛选条件和图注。避免把同源变体当独立重复。图注写清观测支持的具体结论与适用条件。

迭代搜索的结果可对照[智能体图例](agent-systems.md)中的 E11、E12。一个展示修订与证据的对应关系，另一个同时保留全部尝试和入选轨迹。

## 原图索引

页码从 PDF 首页起算，会议链接指向获奖公告。[按构图问题查找原图](index.md)

### R01　速度与质量的取舍

[随包原图](../assets/papers/R01.png) · [D4RT 图 3 · PDF 第 4 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_Efficiently_Reconstructing_Dynamic_Scenes_One_D4RT_at_a_Time_CVPR_2026_paper.pdf#page=4) · [CVPR 2026 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

横轴用对数尺度容纳不同速度，点旁直标模型名。箭头说明两个方向，越界点另标数值。画成本与质量时写清硬件、单位和优劣方向。若截断坐标，明确标出超界值。

### R02　从配对差值到总体关系

[随包原图](../assets/papers/R02.png) · [LLM Debate 图 3 · PDF 第 5 页](https://arxiv.org/pdf/2402.06782v4#page=5) · [ICML 2024 Best Paper](https://icml.cc/virtual/2024/awards_detail)

左图用线连接同一对象的两种条件，空心和实心区分端点。后两图展示差值与判断表现的关系。配对有依据时才连线。保留差值方向和不确定性，图注交代误差线含义，拟合线只说明观察到的关系。

### R03　同一尺度下看趋势反转

[随包原图](../assets/papers/R03.png) · [ResNet 图 4 · PDF 第 5 页](https://openaccess.thecvf.com/content_cvpr_2016/papers/He_Deep_Residual_Learning_CVPR_2016_paper.pdf#page=5) · [CVPR 2016 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

左右两幅分别画普通网络与残差网络。颜色表示深度，线宽区分训练和验证，曲线末端直接标名。比较两个版本时锁定坐标与线型。标出分叉或交叉的位置，保留不利区间，检查细线在缩印后是否可见。

### R04　从修改位置读到消融结果

[随包原图](../assets/papers/R04.png) · [Gated Attention 图 1 · PDF 第 2 页](https://arxiv.org/pdf/2505.06708v1#page=2) · [NeurIPS 2025 Best Paper](https://neurips.cc/virtual/2025/awards_detail)

左侧给五个位置编号，中间沿用相同颜色画相对基线的变化，右侧补充训练曲线。先画干预位置，再画差值。原图中间和右侧的模型规模不同，迁移构图时把各面板的实验条件就近写明。

### R05　从完整轨迹读到终点

[随包原图](../assets/papers/R05.png) · [Genie 图 9 · PDF 第 6 页](https://arxiv.org/pdf/2402.15391v1#page=6) · [ICML 2024 Best Paper](https://icml.cc/virtual/2024/awards_detail)

左侧保留训练全程，中间把各规模的尾段汇总成点，右侧固定模型、改变批大小。学习曲线与终点汇总并排时，标明末点还是尾窗均值。第三幅改变控制变量，应另给图例。

### R06　并排观察多项尺度关系

[随包原图](../assets/papers/R06.png) · [VAR 图 5 · PDF 第 8 页](https://arxiv.org/pdf/2404.02905v2#page=8) · [NeurIPS 2024 Best Paper](https://blog.neurips.cc/2024/12/10/announcing-the-neurips-2024-best-paper-awards/)

四幅小图以模型规模为共同横轴，黑点表示观测，虚线表示拟合。每个指标的方程放在对应面板内。只有数据与问题都支持时才拟合。标记对数轴、拟合区间和单位，避免把外推段画成观测。

### R07　同一色标下比较关系矩阵

[随包原图](../assets/papers/R07.png) · [DenseNet 图 5 · PDF 第 8 页](https://openaccess.thecvf.com/content_cvpr_2017/papers/Huang_Densely_Connected_Convolutional_CVPR_2017_paper.pdf#page=8) · [CVPR 2017 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

三个矩阵共用色标。三角留白体现连接方向，黑框与箭头标出末列的特殊角色。先固定行列顺序和色标范围。区分结构上不适用、缺测与零值，连续量优先选亮度单调的色阶。

### R08　把失败原因放在结果旁

[随包原图](../assets/papers/R08.png) · [BrickGPT 图 6 · PDF 第 8 页](https://openaccess.thecvf.com/content/ICCV2025/papers/Pun_Generating_Physically_Stable_and_Buildable_Brick_Structures_from_Text_ICCV_2025_paper.pdf#page=8) · [ICCV 2025 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

每行固定一个输入，每列改变一个配置。碰撞与不稳定有各自的文字标签，符号辅助区分成败。展示消融案例时保持视角一致，用短标签标出各格的失败类型。总体失败率另用完整样本计算。

### R09　两种条件交叉比较

[随包原图](../assets/papers/R09.png) · [ControlNet 图 8 · PDF 第 7 页](https://arxiv.org/pdf/2302.05543v3#page=7) · [ICCV 2023 Best Paper · Marr Prize](https://www.thecvf.com/?page_id=413#ICCVBest)

左边每行用微型结构图标识一个变体，上方各列区分提示条件。每个格子给出一组输出。适合比较变体与输入条件的交互。保持每格样本数和选择规则一致，必要时单列失败输出。

### R10　把计算时间放回案例

[随包原图](../assets/papers/R10.png) · [VGGT 图 3 · PDF 第 4 页](https://openaccess.thecvf.com/content/CVPR2025/papers/Wang_VGGT_Visual_Geometry_Grounded_Transformer_CVPR_2025_paper.pdf#page=4) · [CVPR 2025 Best Paper](https://www.thecvf.com/?page_id=413#CVPRBest)

每行从输入视图开始，随后是两种方法的同场景重建。耗时直接写在对应结果的角落。视觉效果与成本同时重要时使用。对齐视角、标清测量条件，避免用少数案例代替整体分布。
