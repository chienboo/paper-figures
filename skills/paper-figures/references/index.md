# Figure index

[Architecture](#architecture) · [Method overviews](#method-overviews) · [Agent systems](#agent-systems) · [Results](#results) · [构图与改图](diagram-review.md)

## Choose a reference

Start with the question your figure should answer. An overview can show a whole system, one task, or the structure of a model. A single paper figure can help with several questions. Open the **PNG** and inspect the layout before sketching.

| Search term | What to look for | Examples |
| --- | --- | --- |
| System architecture · 系统架构 | Who owns each resource and which components communicate? | [M11](../assets/papers/M11.png) · [E06](../assets/papers/E06.png) |
| Workflow · 任务流程 | What happens to one item at each step? | [M13](../assets/papers/M13.png) · [M03](../assets/papers/M03.png) |
| Interaction and feedback · 交互与反馈 | Which response changes the next decision? | [M11](../assets/papers/M11.png) · [E03](../assets/papers/E03.png) |
| Model architecture · 模型结构 | Where do representations split, change or merge? | [A01](../assets/papers/A01.png) · [A04](../assets/papers/A04.png) |
| Mechanism · 局部机制 | What does a single operation change? | [M04](../assets/papers/M04.png) · [M14](../assets/papers/M14.png) |
| Motivation and comparison · 动机与对比 | What changes when the input stays fixed? | [M01](../assets/papers/M01.png) · [M06](../assets/papers/M06.png) |
| Teaser · 能力展示 | What becomes possible? | [M05](../assets/papers/M05.png) · [M07](../assets/papers/M07.png) |
| Results · 结果图 | Which observations support the claim? | [R02](../assets/papers/R02.png) · [R08](../assets/papers/R08.png) |

The 47 PNGs in `assets/papers/` are figure crops from the cited PDFs. A, M, and R cover 21 main conference award papers. E covers nine preprints and technical reports. The source links point to the cited pages. The [FigCraft license](../LICENSE.md) excludes these figures. Credit the authors and check the terms of the source paper before reuse.

## Find and inspect originals

Open a PNG directly or use Python 3.10+ from the [skill directory](../SKILL.md). Search and comparison work offline with the standard library.

```sh
python3 scripts/figures.py --search 系统架构 --lang zh
python3 scripts/figures.py --search workflow
python3 scripts/figures.py M14 M15
```

Search lists matching IDs and paper links. Pass IDs to open the printed PNG paths or `selection.html`. Use `--list` to list all entries, `--all` to build `index.html`, or `--cache DIR` to change the output directory. Missing images produce a nonzero exit status. A partial gallery goes to `partial.html`.

To render a new crop from the [cited edition](catalog.json), use `--from-pdf` with PyMuPDF 1.24.3 or later. Add `--offline` to limit this operation to PDFs already in the cache.

## Architecture

Conference links lead to the award announcements. [中文详解](architecture.md)

| ID | Source | Design note |
| --- | --- | --- |
| A01 | [PNG](../assets/papers/A01.png) · [VGGT · Fig. 2](https://openaccess.thecvf.com/content/CVPR2025/papers/Wang_VGGT_Visual_Geometry_Grounded_Transformer_CVPR_2025_paper.pdf#page=3)<br>[CVPR 2025](https://www.thecvf.com/?page_id=413#CVPRBest) | Track each view by color. One long block spans all frames, three short blocks separate them, and a dashed outline marks what repeats. |
| A02 | [PNG](../assets/papers/A02.png) · [UniAD · Fig. 2](https://openaccess.thecvf.com/content/CVPR2023/papers/Hu_Planning-Oriented_Autonomous_Driving_CVPR_2023_paper.pdf#page=3)<br>[CVPR 2023](https://www.thecvf.com/?page_id=413#CVPRBest) | Start from the final decision and work backward. Use a baseline to group the stages it depends on. |
| A03 | [PNG](../assets/papers/A03.png) · [RAFT · Fig. 1](https://arxiv.org/pdf/2003.12039v3#page=2)<br>[ECCV 2020](https://www.thecvf.com/?page_id=413#ECCVBest) | Draw reused features once above the steps that repeatedly update the state. |
| A04 | [PNG](../assets/papers/A04.png) · [Swin Transformer · Fig. 3](https://arxiv.org/pdf/2103.14030v2#page=4)<br>[ICCV 2021](https://www.thecvf.com/?page_id=413#ICCVBest) | Link one stage of the full network to a magnified view of its internal blocks. |
| A05 | [PNG](../assets/papers/A05.png) · [ControlNet · Fig. 3](https://arxiv.org/pdf/2302.05543v3#page=4)<br>[ICCV 2023](https://www.thecvf.com/?page_id=413#ICCVBest) | Align the new branch with the frozen backbone and mark exactly where its outputs enter. |
| A06 | [PNG](../assets/papers/A06.png) · [D4RT · Fig. 2](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_Efficiently_Reconstructing_Dynamic_Scenes_One_D4RT_at_a_Time_CVPR_2026_paper.pdf#page=2)<br>[CVPR 2026](https://www.thecvf.com/?page_id=413#CVPRBest) | Carry the same point and time markers from the query to the predicted output. |
| A07 | [PNG](../assets/papers/A07.png) · [VideoPoet · Fig. 2](https://arxiv.org/pdf/2312.14125v4#page=3)<br>[ICML 2024](https://icml.cc/virtual/2024/awards_detail) | Align spans of tokens with the audio, text and images they encode. |
| A08 | [PNG](../assets/papers/A08.png) · [Genie · Fig. 3](https://arxiv.org/pdf/2402.15391v1#page=4)<br>[ICML 2024](https://icml.cc/virtual/2024/awards_detail) | Keep the branch point visible and show the representation each path produces before they meet. |
| A09 | [PNG](../assets/papers/A09.png) · [DenseNet · Fig. 1](https://openaccess.thecvf.com/content_cvpr_2017/papers/Huang_Densely_Connected_Convolutional_CVPR_2017_paper.pdf#page=1)<br>[CVPR 2017](https://www.thecvf.com/?page_id=413#CVPRBest) | Route skip connections as nested arcs so their source and destination remain visible. |
| A10 | [PNG](../assets/papers/A10.png) · [ResNet · Fig. 5](https://openaccess.thecvf.com/content_cvpr_2016/papers/He_Deep_Residual_Learning_CVPR_2016_paper.pdf#page=6)<br>[CVPR 2016](https://www.thecvf.com/?page_id=413#CVPRBest) | Keep the input and output aligned to isolate what changes inside the block. |

## Method overviews

Conference links lead to the award announcements. [中文详解](overview.md)

| ID | Source | Design note |
| --- | --- | --- |
| M01 | [PNG](../assets/papers/M01.png) · [VAR · Fig. 2](https://arxiv.org/pdf/2404.02905v2#page=2)<br>[NeurIPS 2024](https://blog.neurips.cc/2024/12/10/announcing-the-neurips-2024-best-paper-awards/) | Reuse the same subject across both rows to show how the unit of prediction changes. |
| M02 | [PNG](../assets/papers/M02.png) · [ControlNet · Fig. 2](https://arxiv.org/pdf/2302.05543v3#page=3)<br>[ICCV 2023](https://www.thecvf.com/?page_id=413#ICCVBest) | Align the original blocks. Use a lock for frozen weights and mark both additions along the new conditioning path. |
| M03 | [PNG](../assets/papers/M03.png) · [BrickGPT · Fig. 3](https://openaccess.thecvf.com/content/ICCV2025/papers/Pun_Generating_Physically_Stable_and_Buildable_Brick_Structures_from_Text_ICCV_2025_paper.pdf#page=4)<br>[ICCV 2025](https://www.thecvf.com/?page_id=413#ICCVBest) | Show the failed placement, the state restored and the point where construction resumes. |
| M04 | [PNG](../assets/papers/M04.png) · [Swin Transformer · Fig. 2](https://arxiv.org/pdf/2103.14030v2#page=2)<br>[ICCV 2021](https://www.thecvf.com/?page_id=413#ICCVBest) | Keep the underlying grid fixed so a shift in boundaries explains the operation. |
| M05 | [PNG](../assets/papers/M05.png) · [VGGT · Fig. 1](https://openaccess.thecvf.com/content/CVPR2025/papers/Wang_VGGT_Visual_Geometry_Grounded_Transformer_CVPR_2025_paper.pdf#page=1)<br>[CVPR 2025](https://www.thecvf.com/?page_id=413#CVPRBest) | Align multiple input views with the reconstruction they produce. |
| M06 | [PNG](../assets/papers/M06.png) · [UniAD · Fig. 1](https://openaccess.thecvf.com/content/CVPR2023/papers/Hu_Planning-Oriented_Autonomous_Driving_CVPR_2023_paper.pdf#page=1)<br>[CVPR 2023](https://www.thecvf.com/?page_id=413#CVPRBest) | Keep task symbols stable as the links between perception and planning change. |
| M07 | [PNG](../assets/papers/M07.png) · [VideoPoet · Fig. 1](https://arxiv.org/pdf/2312.14125v4#page=2)<br>[ICML 2024](https://icml.cc/virtual/2024/awards_detail) | Arrange supported inputs and outputs around the same model without implying every input is required. |
| M08 | [PNG](../assets/papers/M08.png) · [Mask R-CNN · Fig. 1](https://arxiv.org/pdf/1703.06870v3#page=1)<br>[ICCV 2017](https://www.thecvf.com/?page_id=413#ICCVBest) | Follow one instance through feature extraction, region selection and mask prediction. |
| M09 | [PNG](../assets/papers/M09.png) · [VAR · Fig. 4](https://arxiv.org/pdf/2404.02905v2#page=5)<br>[NeurIPS 2024](https://blog.neurips.cc/2024/12/10/announcing-the-neurips-2024-best-paper-awards/) | Align representations on either side of the boundary between training stages. |
| M10 | [PNG](../assets/papers/M10.png) · [Taskonomy · Fig. 2](https://arxiv.org/pdf/1804.08328v2#page=3)<br>[CVPR 2018](https://www.thecvf.com/?page_id=413#CVPRBest) | Trace one relationship from a pairwise comparison through a matrix to an edge. |
| M11 | [PNG](../assets/papers/M11.png) · [NLI4VolVis · Fig. 2](https://arxiv.org/pdf/2507.12621v1#page=3)<br>[IEEE VIS 2025](https://ieeevis.org/year/2025/info/awards/best-paper-awards) | Separate preparation from repeated interaction and place tools next to their callers. |
| M12 | [PNG](../assets/papers/M12.png) · [3D Gaussian Splatting · Fig. 2](https://arxiv.org/pdf/2308.04079v1#page=5)<br>[SIGGRAPH 2023](https://s2023.siggraph.org/siggraph-2023-conference-commemorates-50-years-of-innovations-with-growth-in-contributed-works-and-in-person-attendees/index.html) | Use two directions to show the forward rendering pass and the return of gradients. |
| M13 | [PNG](../assets/papers/M13.png) · [OBSD · Fig. 2](https://aclanthology.org/2024.acl-long.831.pdf#page=4)<br>[ACL 2024](https://2024.aclweb.org/program/best_papers/) | Align the oracle bone glyph with its initial decipherment and the refined character. |
| M14 | [PNG](../assets/papers/M14.png) · [Native Sparse Attention · Fig. 2](https://aclanthology.org/2025.acl-long.1126.pdf#page=3)<br>[ACL 2025](https://2025.aclweb.org/program/awards/) | Pair each branch with its mask. Follow the dashed arrow from compressed attention scores to block selection. |
| M15 | [PNG](../assets/papers/M15.png) · [Image Transcreation · Fig. 2](https://aclanthology.org/2024.emnlp-main.573.pdf#page=3)<br>[EMNLP 2024](https://2024.emnlp.org/program/best_papers/) | Give each route its own row and align the operations common to several routes. |

## Results

Conference links lead to the award announcements. [中文详解](results.md)

| ID | Source | Design note |
| --- | --- | --- |
| R01 | [PNG](../assets/papers/R01.png) · [D4RT · Fig. 3](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_Efficiently_Reconstructing_Dynamic_Scenes_One_D4RT_at_a_Time_CVPR_2026_paper.pdf#page=4)<br>[CVPR 2026](https://www.thecvf.com/?page_id=413#CVPRBest) | Label methods near the points and show the scale on the speed axis explicitly. |
| R02 | [PNG](../assets/papers/R02.png) · [LLM Debate · Fig. 3](https://arxiv.org/pdf/2402.06782v4#page=5)<br>[ICML 2024](https://icml.cc/virtual/2024/awards_detail) | Link matched observations before showing their aggregate relationship. |
| R03 | [PNG](../assets/papers/R03.png) · [ResNet · Fig. 4](https://openaccess.thecvf.com/content_cvpr_2016/papers/He_Deep_Residual_Learning_CVPR_2016_paper.pdf#page=5)<br>[CVPR 2016](https://www.thecvf.com/?page_id=413#CVPRBest) | Give the panels common axes and keep the encoding for model depth consistent. |
| R04 | [PNG](../assets/papers/R04.png) · [Gated Attention · Fig. 1](https://arxiv.org/pdf/2505.06708v1#page=2)<br>[NeurIPS 2025](https://neurips.cc/virtual/2025/awards_detail) | Use the same identifiers for the location of an intervention and its measured effect. |
| R05 | [PNG](../assets/papers/R05.png) · [Genie · Fig. 9](https://arxiv.org/pdf/2402.15391v1#page=6)<br>[ICML 2024](https://icml.cc/virtual/2024/awards_detail) | Keep the trajectories next to the endpoint summaries for different scales. |
| R06 | [PNG](../assets/papers/R06.png) · [VAR · Fig. 5](https://arxiv.org/pdf/2404.02905v2#page=8)<br>[NeurIPS 2024](https://blog.neurips.cc/2024/12/10/announcing-the-neurips-2024-best-paper-awards/) | Use points for measurements and lines for fits in panels with comparable axes. |
| R07 | [PNG](../assets/papers/R07.png) · [DenseNet · Fig. 5](https://openaccess.thecvf.com/content_cvpr_2017/papers/Huang_Densely_Connected_Convolutional_CVPR_2017_paper.pdf#page=8)<br>[CVPR 2017](https://www.thecvf.com/?page_id=413#CVPRBest) | Use one color scale across matrices and distinguish a blank cell from a measured zero. |
| R08 | [PNG](../assets/papers/R08.png) · [BrickGPT · Fig. 6](https://openaccess.thecvf.com/content/ICCV2025/papers/Pun_Generating_Physically_Stable_and_Buildable_Brick_Structures_from_Text_ICCV_2025_paper.pdf#page=8)<br>[ICCV 2025](https://www.thecvf.com/?page_id=413#ICCVBest) | Keep each input fixed across variants and mark the specific type of failure. |
| R09 | [PNG](../assets/papers/R09.png) · [ControlNet · Fig. 8](https://arxiv.org/pdf/2302.05543v3#page=7)<br>[ICCV 2023](https://www.thecvf.com/?page_id=413#ICCVBest) | Keep the same control image. Compare model variants by row and text prompts by column. |
| R10 | [PNG](../assets/papers/R10.png) · [VGGT · Fig. 3](https://openaccess.thecvf.com/content/CVPR2025/papers/Wang_VGGT_Visual_Geometry_Grounded_Transformer_CVPR_2025_paper.pdf#page=4)<br>[CVPR 2025](https://www.thecvf.com/?page_id=413#CVPRBest) | Compare outputs for the same scene and print each runtime alongside its result. |

## Agent systems

Version dates refer to the cited preprints and technical reports. [中文详解](agent-systems.md)

| ID | Source | Design note |
| --- | --- | --- |
| E01 | [PNG](../assets/papers/E01.png) · [EvoServe · Fig. 2](https://arxiv.org/pdf/2612.27311v1#page=2)<br>2026-12-16 | Separate the actions in one round from the history of accepted, deferred and discarded changes. |
| E02 | [PNG](../assets/papers/E02.png) · [MUSEA · Fig. 2](https://arxiv.org/pdf/2612.32345v1#page=4)<br>2026-12-19 | Read across the proposals, then follow the selected plan back to a new node in the same tree. |
| E03 | [PNG](../assets/papers/E03.png) · [Skill∞ · Fig. 2](https://arxiv.org/pdf/2610.35434v1#page=4)<br>2026-10-26 | Trace a single geometry error from diagnosis through a proposed edit to verification next to the loop. |
| E04 | [PNG](../assets/papers/E04.png) · [Skill∞ · Fig. 1](https://arxiv.org/pdf/2610.35434v1#page=2)<br>2026-10-26 | Use the shared artifact at the intersection to explain what the two loops have in common. |
| E05 | [PNG](../assets/papers/E05.png) · [MemRSI · Fig. 3](https://arxiv.org/pdf/2611.36706v2#page=6)<br>2026-12-07 | Distinguish a single memory operation from changes to the policy and harness across rounds. |
| E06 | [PNG](../assets/papers/E06.png) · [QwenPaw-Data 2.0 · Fig. 3](https://arxiv.org/pdf/2612.20375v2#page=16)<br>2026-12-19 | Route approved changes back to the owning component and label the proposed cross-task design. |
| E07 | [PNG](../assets/papers/E07.png) · [QwenPaw-Data 2.0 · Fig. 8](https://arxiv.org/pdf/2612.20375v2#page=26)<br>2026-12-19 | Reuse component names from the overview and separate read-only review from execution. |
| E08 | [PNG](../assets/papers/E08.png) · [SOMem · Fig. 2](https://arxiv.org/pdf/2612.12580v1#page=4)<br>2026-12-08 | Align the two versions of the memory tree and identify the policy returned by training. |
| E09 | [PNG](../assets/papers/E09.png) · [SkillPlumber · Fig. 2](https://arxiv.org/pdf/2611.25429v1#page=4)<br>2026-11-19 | Match each instruction to execution steps and distinguish a missed step from one that never applied. |
| E10 | [PNG](../assets/papers/E10.png) · [ASSAY · Fig. 2](https://arxiv.org/pdf/2612.17171v1#page=3)<br>2026-12-10 | Enlarge the point where execution diverges and compare two actions from the same state. |
| E11 | [PNG](../assets/papers/E11.png) · [CLOVER · Fig. 1](https://arxiv.org/pdf/2612.21750v1#page=3)<br>2026-12-14 | Use one schedule label across the revision history, grouped differences and example text. |
| E12 | [PNG](../assets/papers/E12.png) · [EvoServe · Fig. 3](https://arxiv.org/pdf/2612.27311v1#page=6)<br>2026-12-16 | Keep other measurements visible behind the path connecting retained configurations. |
