# FigCraft

给 Codex 一段代码、一张数据表或一份草稿，绘制可编辑的论文插图。

[English](README.md) · [安装](#安装) · [图例](#图例)

[![两阶段检索、查询 Q07 的文档顺序与不同截断位置下的召回率](examples/retrieval.png)](examples/retrieval.svg)

**图 1　给同一批文档重新排序，改变了什么？** 对查询 Q07，相关文档从第三名升至第一名。20 个合成查询中，首位命中的查询由 5 个增加到 9 个。因为候选集合保持不变，前五名的召回率也保持不变。

[可编辑 SVG](examples/retrieval.svg) · [绘图脚本](examples/retrieval.py) · [合成数据](examples/ranks.csv)

## 安装

在有仓库读取权限的 Codex 会话里粘贴以下内容。也可以使用[英文说明中的 GitHub CLI 命令](README.md#install)。

```text
请用 $skill-installer 安装以下技能
仓库 chienboo/paper-figures
路径 skills/paper-figures
```

安装后，在项目中新开一个会话。

```text
$paper-figures 读一下方法章节。
用一个失败案例串起诊断、修订和复核。
给我可编辑的 SVG、预览和图注。
```

```text
$paper-figures 按样本编号对齐两版结果。
分别画出修复和新增回归，保留绘图脚本。
```

## 图例

前三组来自 21 篇顶会获奖论文，智能体专题另选了 9 篇预印本与技术报告。各组都附原文链接、图号、页码和构图点评。

| 图例集 | 从一张图开始 |
| --- | --- |
| [架构图 · 10 张](skills/paper-figures/references/architecture.md) | A01 · 多路输入如何在共享主干中汇合？ |
| [方法总览 · 15 张](skills/paper-figures/references/overview.md) | M11 · 智能体按什么顺序调用工具？ |
| [实验结果 · 10 张](skills/paper-figures/references/results.md) | R02 · 如何从配对差值读出总体趋势？ |
| [智能体系统 · 12 张](skills/paper-figures/references/agent-systems.md) | E03 · Skill∞ 如何把六步循环和多轮历史放在一起？ |

<details>
<summary>把几张原图放在一起看</summary>

在技能目录下使用 Python 3.10 或更新版本。只列清单无需安装第三方包。

```sh
cd "${CODEX_HOME:-$HOME/.codex}/skills/paper-figures"
python3 scripts/figures.py --list --lang zh
python3 -m pip install "PyMuPDF>=1.24.3"
python3 scripts/figures.py E01 E02 E03 --lang zh
```

最后一条命令会获取 EvoServe、MUSEA 和 Skill∞ 的指定论文版本，在本机生成三张 PNG 和一页对照图册。终端会输出文件路径。

- 默认写入 `~/.cache/paper-figures/`，可用 `--cache 目录` 更改。选图生成 `selection.html`，完整图册生成 `index.html`。
- `--all` 生成全部 47 张图，首次需要约 260 MB 下载量。已有缓存时可用 `--offline` 离线生成。
- [来源清单](skills/paper-figures/references/catalog.json)记录原文链接、页码、裁剪区域和文件校验值。来源文件变化导致校验失败时，可按指南中的图号查阅原文。

论文和原图按需下载到本机，版权归相应作者及权利人。引用或改编时请注明来源并核对授权。

</details>
