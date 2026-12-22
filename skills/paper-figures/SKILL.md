---
name: paper-figures
description: "Design, draw, revise or review research figures for computer science, software engineering and ML papers. Use for architecture diagrams, method overviews, pipelines, agent workflows, quantitative plots, and finding visual references in papers. Supports English and Chinese (论文绘图、架构图、方法总览、实验结果图)."
---

# FigCraft

Identify the question the figure should answer. Start with the manuscript, implementation or data, even if there is no sketch. For revisions, preserve the choices the user likes. A cited example may signal a preference for scale, detail, hierarchy or typography. Choose the layout that fits the evidence.

Use the manuscript language for labels unless the user specifies one. Follow the user's language when discussing the work.

## Select a view

The [figure index](references/index.md) gives a design note and paper link for each example. The linked Chinese guides expand on individual figures. Read only what the task needs.

- **[Architecture](references/architecture.md)** shows components and the objects they exchange. Name the object and direction on ambiguous edges. Walk a normal path and, when applicable, a failure path. Distinguish reads from writes and a retry from a persistent update.
- **[Method](references/overview.md)** explains what changes. Track one concrete input through the decisive operation. Compare serial refinement (M13), simultaneous branches (M14), mutually exclusive alternatives (M15), feedback (M12) or multiple agents (M11). An opening figure may focus on the main capability.
- **[Results](references/results.md)** show effect size, conditions, costs and uncertainty. Match observations by key for paired comparisons. Report the unit of analysis, denominator, failures and missing cases. Separate absolute from relative change. Define error bars and verify at least one main result and one exception against the source.
- **[Agent systems](references/agent-systems.md)** offer examples across the three views. See E03 for a revision alongside its history, E02 for a search tree with multiple roles and E06–E07 for an overview paired with a detail. Use a loop only when the process actually repeats. Identify who can accept a change, when it takes effect and what ends the cycle.

VGGT illustrates the difference between capability (M05), architecture (A01) and a comparison (R10). When combining views, align the intervention and its evidence by name, position or example ID.

## Consult references

When asked for inspiration, show relevant figures with the paper title, figure number and the specific feature worth borrowing. Inspect the figure itself. If an image is unavailable, distinguish any inference from the caption.

Open the linked PDF page, or run [figures.py](scripts/figures.py) from the skill directory to compare crops. It uses the editions and coordinates in [catalog.json](references/catalog.json).

```sh
python3 scripts/figures.py --list
python3 scripts/figures.py E03 M11
```

Rendering needs Python 3.10+ and PyMuPDF 1.24.3+. Selected public PDFs are cached locally. Use `--offline` for cached files or `--lang zh` for Chinese notes. Inspect the generated PNGs or HTML comparison. Respect the original licenses and attribute reused material.

## Draw and verify

1. Trace the claims to sources. Keep proposals, implemented paths, illustrative inputs and measured results distinguishable. Use the publication's column width or state a working width.
2. Arrange the main reading path before adding secondary routes. If every step looks like the same text box, expose the object being transformed, such as a diff, matrix or pair of outputs.
3. Use alignment to show correspondence and spacing to group related elements. Pair color with shape, line style or direct labels. Move implementation detail to a caption or inset when it impairs reading.
4. Keep editable text, connectors and semantic groups in SVG, draw.io or native slide objects. Generate quantitative plots from the source table or a checked summary using a rerunnable script. Never invent observations. Follow project conventions and requested formats.
5. Open the actual export. Check legibility at final size, arrow endpoints, clipping, glyphs, math, grayscale contrast and PDF fonts. Correct the source and render again when needed. Identify any check you could not perform.

Deliver the source, rendered figure and a usable caption. For manuscripts, prefer a vector PDF plus a preview unless another format was requested. Mention data provenance and assumptions where relevant. If a reference shaped the design, specify the figure and what it contributed.

## Maintain the collection

For A, M and R, verify the main conference Best Paper award (Marr Prize at ICCV), title, edition, page and figure number. Keep runners-up, nominations and separate track awards outside those groups. E records recent systems papers and technical reports with version dates. When asked specifically for award papers, use only confirmed winners. For new examples, inspect both the main diagrams and the appendix and select individual figures for the visual technique they illustrate.
