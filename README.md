<h1 align="center"><img src="skills/paper-figures/assets/figcraft.svg" alt="" width="44" height="44" align="absmiddle"> FigCraft</h1>

<p align="center">Draw clear research figures in Codex.</p>

<p align="center">
  <a href="https://github.com/chienboo/paper-figures/stargazers"><img src="docs/badges/stars.svg" alt="GitHub stars" height="26"></a>
  <a href="skills/paper-figures/references/index.md"><img src="docs/badges/figures.svg" alt="Browse 47 figures" height="26"></a>
  <a href="#figure-references"><img src="docs/badges/papers.svg" alt="References from 30 papers" height="26"></a>
</p>

<p align="center">
  <a href="skills/paper-figures/assets/system-architecture.svg"><img src="skills/paper-figures/assets/system-architecture.svg" alt="System architecture with a scheduler, workers and shared storage." width="30%"></a>&ensp;
  <a href="skills/paper-figures/assets/figure-workflow.svg"><img src="skills/paper-figures/assets/figure-workflow.svg" alt="A collaborative cycle of planning, editing, checking and archiving a draft." width="30%"></a>&ensp;
  <a href="skills/paper-figures/assets/distributions.svg"><img src="skills/paper-figures/assets/distributions.svg" alt="Three synthetic samples with their marginal distributions." width="30%"></a>
</p>

<p align="center">
  <a href="#install">Install</a>&ensp;
  <a href="#examples">Examples</a>&ensp;
  <a href="https://github.com/chienboo/paper-figures/archive/refs/heads/main.zip" title="Download ZIP">↓ ZIP</a>&ensp;
  <a href="#print-preview">PDF</a>&ensp;
  <a href="README.zh-CN.md">中文</a>
</p>

## Install

FigCraft is licensed for [noncommercial research and study](LICENSE.md) only. You may publish your original figures. Commercial use or distribution outside your group requires [prior written permission](https://github.com/chienboo/paper-figures/issues/new?title=FigCraft%20license%20request).

Copy [skills/paper-figures](skills/paper-figures/) into `${CODEX_HOME:-$HOME/.codex}/skills/`. For the standalone skill ZIP, extract its `paper-figures` folder directly there. Keep `SKILL.md`, `LICENSE.md`, `assets/`, `references/`, `scripts/`, and `agents/` together.

Open a new Codex conversation in your project and point to your method, code, or sketch.

> $paper-figures Draw the method in methods.md across two columns. Follow one sample through the key changes. Keep labels short and export SVG and PDF.

## Examples

Before sketching, FigCraft opens a relevant conference figure to study how the authors use space, alignment, and labels. It then draws your method using your own material.

- **Editable SVGs** · Explore the [layered system](skills/paper-figures/assets/system-architecture.svg), [review cycle](skills/paper-figures/assets/figure-workflow.svg) and [joint distribution](skills/paper-figures/assets/distributions.svg) shown above. The plot uses synthetic data.
- **Image stitching** · Compare [matching landmarks](skills/paper-figures/assets/stitching-overview.svg) with [filtering and retry logic](skills/paper-figures/assets/stitching.svg). [Design notes (中文)](skills/paper-figures/references/architecture.md#共享参数与跨阶段回退)
- [**Two stages, one glyph**](skills/paper-figures/assets/papers/M13.png) · The intermediate glyph shows what the second stage refines. [OBSD, ACL 2024, Fig. 2](https://aclanthology.org/2024.acl-long.831.pdf#page=4)
- [**Three attention paths**](skills/paper-figures/assets/papers/M14.png) · The masks show which positions each branch covers. [Native Sparse Attention, ACL 2025, Fig. 2](https://aclanthology.org/2025.acl-long.1126.pdf#page=3)
- [**Retrieval results**](examples/retrieval.svg) · Rebuild the plot from [synthetic ranks](examples/ranks.csv) with the [Python script](examples/retrieval.py).

| Task | Example request |
| --- | --- |
| Critique | `$paper-figures Where might readers lose the main path? Give feedback only.` |
| Refine | `$paper-figures Keep the layout. Show which decision changes when the tool returns a result.` |
| Find references | `$paper-figures Find two paper figures showing branches that merge and branches that stay separate.` |

## Figure references

The [figure index](skills/paper-figures/references/index.md) includes 47 local PNGs with design notes and source links. The first 35 come from 21 conference award papers. The remaining 12 cover nine agent systems preprints and reports.

[Choose a reference by question](skills/paper-figures/references/index.md#choose-a-reference) or filter the offline gallery. One figure can illustrate several relationships.

| Focus | What to compare |
| --- | --- |
| System architecture | E06 shows component boundaries. E07 expands one subsystem. |
| Workflow | M13 aligns intermediate outputs. M03 shows where work resumes after a failure. |
| Interaction and feedback | M11 follows a tool call. E03 follows one round of collaboration. |
| Model architecture | A03 separates fixed features from changing state. A04 expands a stage. |

Open **PNG** in any index row to view the image offline. To search or compare figures, run these commands with Python 3.10 or later.

```sh
cd "${CODEX_HOME:-$HOME/.codex}/skills/paper-figures"
python3 scripts/figures.py --search "system architecture"
python3 scripts/figures.py E06 E07
python3 scripts/figures.py --all
```

Open `selection.html` for the pair or `index.html` for the full gallery. Both use the bundled images. The [reference guide](skills/paper-figures/references/index.md#find-and-inspect-originals) covers PDF rendering and custom output paths.

The 47 figure crops are excluded from the FigCraft license. Check the terms of each source paper before reusing a figure and credit its authors.

## Print preview

Open the [viewer](skills/paper-figures/assets/diagram-check.html) locally in a browser. Choose a workflow or system diagram, or open an SVG, PNG, JPEG, or WebP file. Switch to grayscale or shrink the image to check which path stands out.

For a standalone PDF, run the [proof tool](skills/paper-figures/scripts/proof.py) from the skill directory with PyMuPDF 1.24.3 or later. Replace 175 with the width in millimeters that the entire page will occupy in the manuscript.

```sh
python3 scripts/proof.py figure.pdf --width-mm 175 --out proof
```

Inspect the 300 dpi color and grayscale PNGs and the thumbnail. The tool reports effective sizes for extractable text and checks font embedding. Check outlined labels and equations visually.

<details>
<summary>Maintaining the collection</summary>

For A, M, and R, verify the main conference Best Paper award (Marr Prize at ICCV) against the official announcement. Exclude nominations, runners-up, and track awards. E entries identify the preprint or report edition by date. Check the page, figure number, and crop against that edition, then update the PNG, catalog, and both language guides. Run `python3 -B -m unittest discover -s tests -v` at the repository root. PDF proof tests run when PyMuPDF is installed.

</details>
