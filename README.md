# paper-figures

一个给 Codex 用的中文论文绘图技能。从一段方法描述、实现代码、数据表或现有图稿出发，设计论文中的架构图、方法总览和实验结果图。也可以只找参考，看看同一件事有哪些画法。

## 从哪里开始

| 想讲清的问题 | 可以翻看的图例 |
| --- | --- |
| 组件之间传递什么，失败后从哪里重试？ | [架构图 · 10 张](skills/paper-figures/references/architecture.md) |
| 关键步骤改变了什么，具体例子如何贯穿流程？ | [方法总览与流程图 · 15 张](skills/paper-figures/references/overview.md) |
| 收益、代价和退化出现在哪些条件下？ | [实验结果 · 10 张](skills/paper-figures/references/results.md) |
| 多个智能体如何协作，一轮改动怎样进入版本历史？ | [近期智能体系统 · 12 张](skills/paper-figures/references/agent-systems.md) |

前三组来自 21 篇获奖论文，条目链接到论文原文和会议奖项。智能体专题另外收录 9 篇预印本与技术报告。47 张图的构图建议都可按需取舍。

## 安装到 Codex

在有仓库读取权限的 Codex 会话中发送以下请求。

> 请用 $skill-installer 从 https://github.com/chienboo/paper-figures/tree/main/skills/paper-figures 安装 paper-figures。

也可以用已登录的 GitHub CLI 安装到用户技能目录。以下命令用于全新安装，已有同名目录时会停止。

```sh
skills="${CODEX_HOME:-$HOME/.codex}/skills"
tmp="$(mktemp -d)" &&
  gh repo clone chienboo/paper-figures "$tmp/repo" -- --depth=1 &&
  mkdir -p "$skills" &&
  test ! -e "$skills/paper-figures" &&
  cp -R "$tmp/repo/skills/paper-figures" "$skills/"
```

安装后在新会话中输入 `$paper-figures`，例如

> $paper-figures 读一下方法章节，画一张可编辑的总览图。我喜欢 Skill∞ 图 2 里用一个例子说明修订过程的方式，版式可以自由选。

> $paper-figures 看这份结果表，比较两版在相同输入上的变化，把修复和新增回归分别画出来。

> $paper-figures 先给我三张能看清评审和回退路径的论文原图，讲讲各自的读图顺序。

## 生成本地图册

[技能正文](skills/paper-figures/SKILL.md)和上面的指南可直接阅读。需要看裁出的原图时，可在安装后的技能目录使用可选脚本。仅列出清单无需安装第三方包。

```sh
cd "${CODEX_HOME:-$HOME/.codex}/skills/paper-figures"
python3 scripts/figures.py --list
python3 -m pip install "PyMuPDF>=1.24.3"
python3 scripts/figures.py E01 E02 E03
```

用 Python 3.10 或更新版本运行。最后一条命令会获取 EvoServe、MUSEA 和 Skill∞ 的指定论文版本，生成三张 PNG 和一页对照图册。终端会输出文件路径。

- 默认写入 `~/.cache/paper-figures/`，可用 `--cache 目录` 更改。选图生成 `selection.html`，完整图册生成 `index.html`。
- `--all` 生成全部 47 张图，首次运行约下载 260 MB。已缓存的论文会复用，`--offline` 限定只读本机缓存。
- [来源清单](skills/paper-figures/references/catalog.json)保存原文链接、页码、裁剪区域与文件校验值。若来源文件更新导致校验失败，可按指南中的图号查阅原文。

仓库只保存技能、图例索引、构图点评与工具。论文及原图由本机按需获取，版权归相应作者及权利人。引用或改编时请注明来源并核对授权。
