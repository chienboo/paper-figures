# FigCraft

把论文方法、代码或草图画成可编辑的框架图。已有图可以单独评审，或保留构图，只改让读者看错的地方。

[English](README.md) · [安装](#安装) · [构图与改图](skills/paper-figures/references/diagram-review.md) · [顶会原图](#顶会原图)

[![三路材料汇入初稿。诊断、治疗与综合审阅依次执行，只有综合审阅在修订后回到预检。](skills/paper-figures/assets/framework.zh-CN.svg)](skills/paper-figures/assets/framework.zh-CN.svg)

**一份报告，五个阶段。** 这张原创示例用一个虚构病例展示诊疗报告工作流。上排三组材料共同进入下排的初稿。看初稿和报告的第二行，病历只有一次血压升高记录，没有高血压确诊史，诊断审阅把“高血压已确诊”改成“血压升高，待复测”。降糖方案保留。

[可编辑 SVG](skills/paper-figures/assets/framework.zh-CN.svg) · [英文图](skills/paper-figures/assets/framework.svg) · [连线为什么从整组引出](skills/paper-figures/references/diagram-review.md#一份报告的五个阶段)

[另一张原创示例用影像拼接展示共享编码器与跨阶段回退。](skills/paper-figures/references/architecture.md#共享参数与跨阶段回退)

## 安装

有本地副本时，把含 `SKILL.md` 的 `paper-figures` 文件夹放到 `${CODEX_HOME:-$HOME/.codex}/skills/`。源码仓库里的技能位于 [skills/paper-figures](skills/paper-figures/)。也可以在有仓库读取权限的 Codex 会话里安装 GitHub 上的版本。

```text
请用 $skill-installer 从 chienboo/paper-figures 安装 skills/paper-figures
```

安装后，在项目里新开一个会话。例如，打开方法章节、现有图或图源后，按需要选一句。

| 想做什么 | 可以直接这样说 |
| --- | --- |
| 从代码画图 | `$paper-figures 从默认入口画出这套工作流。把几路输入汇到起草处，画清修订后从哪里重来。给我可编辑 SVG 和双栏 PDF。` |
| 只评图 | `$paper-figures 这张图看不出几个阶段。哪里最容易读错？先给建议。` |
| 局部精修 | `$paper-figures 保留这版布局和文字，帮我改一下汇入线、回线和重复的边框。` |
| 找原图 | `$paper-figures 找两张顶会原图，对比多路协作和互斥方案的画法。` |

画框架图可以直接用方法或实现。需要[结果图](skills/paper-figures/references/results.md)时，指定数据文件和想比较的量。

## 顶会原图

[图例索引](skills/paper-figures/references/index.md)收录 47 张图的原文页、图号与构图点评。前三组来自 21 篇顶会获奖论文，智能体专题另选 9 篇预印本与技术报告。

| 图例 | 值得对照的画法 |
| --- | --- |
| [架构图](skills/paper-figures/references/architecture.md) | A03 把固定输入与反复更新的状态分开，A04 把总图中的一个模块放大。 |
| [方法总览](skills/paper-figures/references/overview.md) | M14 的分支汇成同一个输出，M15 的备选方案在各自的输出处结束。 |
| [结果图](skills/paper-figures/references/results.md) | R08 按行固定输入，R09 按列固定提示条件。 |
| [智能体系统](skills/paper-figures/references/agent-systems.md) | E03 把一轮改动、历史与实例并排呈现，E06 和 E07 分开讲总图与局部。 |

## 本地看图与校样

在本机用浏览器打开[看图工具](skills/paper-figures/assets/diagram-check.html)，可切换中英文示例，或打开自己的 SVG、PNG、JPEG、WebP 查看灰度和缩略效果。文件在本地读取。

以下命令在技能目录执行。检索只需 Python 3.10 或更新版本，可以直接搜构图问题、图号、论文或会议。

```sh
cd "${CODEX_HOME:-$HOME/.codex}/skills/paper-figures"
python3 scripts/figures.py --search 回退 --lang zh
```

并排查看论文原图和校样自己的 PDF 都用 PyMuPDF。已有环境时可直接使用其中的 Python。

```sh
python3 -m pip install "PyMuPDF>=1.24.3"
python3 scripts/figures.py M14 M15 --lang zh
python3 scripts/proof.py figure.pdf --width-mm 175 --out proof
```

- 取图命令会校验[论文版本](skills/paper-figures/references/catalog.json)，打印原图和 `selection.html` 的位置。默认缓存在 `~/.cache/paper-figures/`，可用 `--cache 目录` 指定位置。已有 PDF 时加 `--offline`。用 `--all` 生成完整的 `index.html`，首次下载约 260 MB。部分取图失败时，成功的条目另存为 `partial.html`。
- 校样命令把单图 PDF 的整页宽度设为 175 mm 试排，请按实际版心替换。输出 300 dpi 彩色图、灰度图和缩略图，并报告可提取文字的字号范围和字体嵌入情况。原 PDF 保持不变。

论文和原图按需获取，版权归相应作者及权利人。引用或改编时请注明来源并核对授权。
