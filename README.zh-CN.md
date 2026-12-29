<h1 align="center"><img src="skills/paper-figures/assets/figcraft.svg" alt="" width="44" height="44" align="absmiddle"> FigCraft</h1>

<p align="center">用 Codex 画论文图，让图形讲清方法。</p>

<p align="center">
  <a href="https://github.com/chienboo/paper-figures/stargazers"><img src="docs/badges/stars.svg" alt="查看 GitHub 收藏者" height="26"></a>
  <a href="skills/paper-figures/references/index.md"><img src="docs/badges/figures.svg" alt="浏览 47 张论文原图" height="26"></a>
  <a href="#论文原图"><img src="docs/badges/papers.svg" alt="查看 30 篇论文的来源" height="26"></a>
</p>

<p align="center">
  <a href="skills/paper-figures/assets/system-architecture.svg"><img src="skills/paper-figures/assets/system-architecture.svg" alt="系统架构。调度服务与工作节点共享数据层。" width="30%"></a>&ensp;
  <a href="skills/paper-figures/assets/figure-workflow.svg"><img src="skills/paper-figures/assets/figure-workflow.svg" alt="协作流程。围绕同一份草稿规划、编辑、检查和归档。" width="30%"></a>&ensp;
  <a href="skills/paper-figures/assets/distributions.svg"><img src="skills/paper-figures/assets/distributions.svg" alt="合成数据示例。散点图与上方、右侧的边缘分布。" width="30%"></a>
</p>

<p align="center">
  <a href="#安装">安装</a>&ensp;
  <a href="#更多示例">示例</a>&ensp;
  <a href="https://github.com/chienboo/paper-figures/archive/refs/heads/main.zip" title="下载 ZIP">↓ ZIP</a>&ensp;
  <a href="#出图校样">校样</a>&ensp;
  <a href="README.md">English</a>
</p>

## 安装

FigCraft [仅限非商业研究与学习](LICENSE.md#中文说明)。你可以发表自己绘制的原创图。商用或向小组外分发 FigCraft 须事先取得书面授权。[申请授权](https://github.com/chienboo/paper-figures/issues/new?title=FigCraft%20license%20request)

把 [skills/paper-figures](skills/paper-figures/) 整个目录复制到 `${CODEX_HOME:-$HOME/.codex}/skills/`。如果用独立技能包，将压缩包里的 `paper-figures` 文件夹直接解压到这里，保留 `LICENSE.md` 和完整目录结构。

在项目里新开一个 Codex 会话，指出要画的方法、代码或草图。

> $paper-figures 根据 methods.md 画一张跨双栏的方法图。用同一个样本展示关键变化，图内只留短标签。给我 SVG 和 PDF。

## 更多示例

动笔前，FigCraft 会先打开相关顶会原图，看作者怎样安排主次、对齐对象、精简标签，再用你的材料构图。

- **首页作品** · [分层架构](skills/paper-figures/assets/system-architecture.svg)、[协作流程](skills/paper-figures/assets/figure-workflow.svg)和[联合分布](skills/paper-figures/assets/distributions.svg)均可编辑。分布图使用合成数据。
- **影像拼接** · 从[地标对应](skills/paper-figures/assets/stitching-overview.svg)到[误匹配筛选与重试](skills/paper-figures/assets/stitching.svg)，对比[同一方法的两种画法](skills/paper-figures/references/architecture.md#共享参数与跨阶段回退)。
- [**两步精修**](skills/paper-figures/assets/papers/M13.png) · 对照中间字形和最终字形，能直接看出第二步改了哪一笔。[OBSD，ACL 2024 图 2](https://aclanthology.org/2024.acl-long.831.pdf#page=4)
- [**三路注意力**](skills/paper-figures/assets/papers/M14.png) · 三张掩码分别画出每条分支覆盖的位置。[Native Sparse Attention，ACL 2025 图 2](https://aclanthology.org/2025.acl-long.1126.pdf#page=3)
- [**检索结果**](examples/retrieval.svg) · 用[合成数据](examples/ranks.csv)和 [Python 脚本](examples/retrieval.py)复现这张[结果图](skills/paper-figures/references/results.md)。

| 任务 | 可以直接这样说 |
| --- | --- |
| 只评图 | `$paper-figures 这张图哪里最容易让人看错主流程？只给建议。` |
| 局部精修 | `$paper-figures 保留布局，画清工具返回的结果会改变哪一步。` |
| 找参考 | `$paper-figures 找两张顶会原图，对比多路协作和互斥方案的画法。` |

## 论文原图

[原图索引](skills/paper-figures/references/index.md)中的 47 张图均随包提供，点每行的 **PNG** 就能离线看图。前 35 张来自 21 篇顶会获奖论文，另 12 张来自 9 篇智能体预印本和技术报告。每张图都附原文页、图号与构图点评。

同一套方法可以从不同角度画。[按问题选图](skills/paper-figures/references/index.md#choose-a-reference)，或在离线图库中筛选。

| 想讲清什么 | 参考图 |
| --- | --- |
| [系统架构](skills/paper-figures/references/architecture.md#系统架构) | E06 画出组件边界，E07 放大一个子系统。 |
| [任务流程](skills/paper-figures/references/overview.md#任务流程) | M13 对齐中间产物，M03 画出失败后从哪里继续。 |
| [交互与反馈](skills/paper-figures/references/agent-systems.md) | M11 画工具调用，E03 展开一轮协作。 |
| [模型结构](skills/paper-figures/references/architecture.md#模型结构) | A03 区分固定特征和反复更新的状态，A04 展开局部计算。 |

用 Python 3.10 或更新版本即可离线检索、并排看图或浏览整套图库。

```sh
cd "${CODEX_HOME:-$HOME/.codex}/skills/paper-figures"
python3 scripts/figures.py --search 系统架构 --lang zh
python3 scripts/figures.py E06 E07 --lang zh
python3 scripts/figures.py --all --lang zh
```

打开命令输出的 `selection.html` 对照两张图，或用 `index.html` 浏览全部原图。若需指定输出目录或重新从 PDF 取图，见[图库用法](skills/paper-figures/references/index.md#find-and-inspect-originals)。

47 张论文原图不在 FigCraft 的授权范围内。转载或改编前请核对原文的许可条款，注明原作者和出处。

## 出图校样

在本机用浏览器打开[看图工具](skills/paper-figures/assets/diagram-check.html)，切换任务流程、系统架构等示例，或载入自己的 SVG、PNG、JPEG、WebP。切换到灰度或缩小画面，看看哪条路径最醒目。

安装 PyMuPDF 后，在技能目录运行[校样脚本](skills/paper-figures/scripts/proof.py)。将 175 换成整页图在论文中实际占用的宽度，单位为毫米。

```sh
python3 scripts/proof.py figure.pdf --width-mm 175 --out proof
```

对照 300 dpi 彩色图、灰度图和缩略图。脚本报告可提取文字的字号范围和字体嵌入情况，转成轮廓的标签和公式需要看成图核对。
