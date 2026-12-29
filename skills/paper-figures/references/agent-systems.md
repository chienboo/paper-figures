# 智能体系统图例

同一个工具调用可以有几种画法。先看 [M11 · NLI4VolVis 图 2](../assets/papers/M11.png)，沿右侧回路追踪一轮，再按论文的重点取舍。

- **系统架构**。固定调用者、工具与存储的位置，标出谁能读写。对照 [E06](../assets/papers/E06.png) 和 [E07](../assets/papers/E07.png)。
- **任务流程**。沿一次请求，只展示会改变结果或去向的步骤。对照 [M03](../assets/papers/M03.png) 的失败、恢复与继续执行。
- **交互与反馈**。展开一次调用，画出返回值影响了哪个决定。多轮协作时让同一角色保持在同一位置，对齐前后状态。对照 [E03](../assets/papers/E03.png) 的一轮操作与旁边的实例。

## 多轮协作

- **角色多**。E03 的中央是一轮协作，左侧是版本与评审，右侧用同一个几何问题示范诊断、修改和验证。首图可像 E04 一样只保留共享对象和关键操作。
- **轮次多**。E01 把单轮操作和版本历史分层。E02 让选取父节点和写入子节点共用一棵树。顺序重试沿时间展开，确有分叉再画树。
- **权限不同**。E05、E08 区分执行与更新。把只读检查、当前修改和跨任务写回分别接到实际执行者。
- **改动很小**。E09 放大一条指令及对应动作。E10 在路径分叉处展开对比。需要呈现已有结果时再看 E11、E12。

## 原图速查

下表按 2026 年 10–12 月的 arXiv 预印本与技术报告版本标注，日期对应所引版本。E 组按构图选入，获奖论文请查[索引](index.md)中的 A、M、R 组。

| 图例 | 画面中值得看的细节 | 论文原图 | 版本日期 |
| --- | --- | --- | --- |
| E01 · 方法总览 | 中心环下方独立展开版本支路 | [PNG](../assets/papers/E01.png) · [EvoServe 图 2 · PDF 第 2 页](https://arxiv.org/pdf/2612.27311v1#page=2) | 2026-12-16 |
| E02 · 方法总览 | 提案、评审和执行沿上下两排折返 | [PNG](../assets/papers/E02.png) · [MUSEA 图 2 · PDF 第 4 页](https://arxiv.org/pdf/2612.32345v1#page=4) | 2026-12-19 |
| E03 · 方法总览 | 中央动作、左侧历史和右侧示例 | [PNG](../assets/papers/E03.png) · [Skill∞ 图 2 · PDF 第 4 页](https://arxiv.org/pdf/2610.35434v1#page=4) | 2026-10-26 |
| E04 · 方法总览 | 双环共享对象，局部展开文件结构 | [PNG](../assets/papers/E04.png) · [Skill∞ 图 1 · PDF 第 2 页](https://arxiv.org/pdf/2610.35434v1#page=2) | 2026-10-26 |
| E05 · 架构图 | 上排执行，下排修改与验证 | [PNG](../assets/papers/E05.png) · [MemRSI 图 3 · PDF 第 6 页](https://arxiv.org/pdf/2611.36706v2#page=6) | 2026-12-07 |
| E06 · 架构图 | 区分当前任务和拟议的跨任务更新 | [PNG](../assets/papers/E06.png) · [QwenPaw-Data 2.0 图 3 · PDF 第 16 页](https://arxiv.org/pdf/2612.20375v2#page=16) | 2026-12-19 |
| E07 · 架构图 | 放大执行器，标出复核权限 | [PNG](../assets/papers/E07.png) · [QwenPaw-Data 2.0 图 8 · PDF 第 26 页](https://arxiv.org/pdf/2612.20375v2#page=26) | 2026-12-19 |
| E08 · 架构图 | 用两棵树演示记忆更新，单独排训练过程 | [PNG](../assets/papers/E08.png) · [SOMem 图 2 · PDF 第 4 页](https://arxiv.org/pdf/2612.12580v1#page=4) | 2026-12-08 |
| E09 · 方法总览 | 让指令和轨迹按执行位置对应 | [PNG](../assets/papers/E09.png) · [SkillPlumber 图 2 · PDF 第 4 页](https://arxiv.org/pdf/2611.25429v1#page=4) | 2026-11-19 |
| E10 · 方法总览 | 从共同前缀放大到干预前后 | [PNG](../assets/papers/E10.png) · [ASSAY 图 2 · PDF 第 3 页](https://arxiv.org/pdf/2612.17171v1#page=3) | 2026-12-10 |
| E11 · 实验结果 | 把修订方案、分组差值和例子对齐 | [PNG](../assets/papers/E11.png) · [CLOVER 图 1 · PDF 第 3 页](https://arxiv.org/pdf/2612.21750v1#page=3) | 2026-12-14 |
| E12 · 实验结果 | 浅点保留所有尝试，连线强调延续的配置 | [PNG](../assets/papers/E12.png) · [EvoServe 图 3 · PDF 第 6 页](https://arxiv.org/pdf/2612.27311v1#page=6) | 2026-12-16 |
