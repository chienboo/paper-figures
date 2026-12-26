# FigCraft

Turn a methods section, code or a sketch into an editable framework diagram with Codex. For an existing figure, ask for a critique or refine a specific part of the drawing.

[Install](#install) · [Figure index](skills/paper-figures/references/index.md) · [Print preview](#inspect-a-figure) · [简体中文](README.zh-CN.md)

[![Case facts, clinical targets and retrieved guidance feed a draft. The diagnosis changes during review while the treatment stays in place.](skills/paper-figures/assets/framework.svg)](skills/paper-figures/assets/framework.svg)

**One report through five stages.** In this original workflow illustration, three sets of inputs feed the draft. Compare the second line of the draft and the final report. The fictional patient has one high blood pressure reading and no prior hypertension diagnosis. Review replaces the diagnosis with a request to check again. Only the joint checks repeat after a revision.

[Editable SVG](skills/paper-figures/assets/framework.svg) · [Chinese figure](skills/paper-figures/assets/framework.zh-CN.svg) · [Design notes (中文)](skills/paper-figures/references/diagram-review.md#一份报告的五个阶段)

[A second example shows a shared encoder and a retry across several stages in image stitching.](skills/paper-figures/assets/stitching.svg)

## Install

Place the `paper-figures` folder containing `SKILL.md` under `${CODEX_HOME:-$HOME/.codex}/skills/`. In this repository that folder is [skills/paper-figures](skills/paper-figures/). To use the version on GitHub, ask Codex from an account with read access.

```text
Use $skill-installer to install skills/paper-figures from chienboo/paper-figures on GitHub.
```

<details>
<summary>Install with the GitHub CLI</summary>

Sign in with `gh auth login` first. The copy step skips an existing installation.

```sh
skills="${CODEX_HOME:-$HOME/.codex}/skills"
tmp="$(mktemp -d)" &&
  gh repo clone chienboo/paper-figures "$tmp/repo" -- --depth=1 &&
  mkdir -p "$skills" &&
  test ! -e "$skills/paper-figures" &&
  cp -R "$tmp/repo/skills/paper-figures" "$skills/"
```

</details>

Start a new Codex conversation in your project. Choose a request that fits the material at hand.

| Task | Example |
| --- | --- |
| Draw from code | `$paper-figures Draw the default pipeline. Show what flows into the draft and where a revision restarts. Give me editable SVG and a two-column PDF.` |
| Critique | `$paper-figures Where might a reader lose the main path in this diagram? Give feedback only.` |
| Refine | `$paper-figures Keep the layout and labels. Reroute the shared inputs and lighten the nested borders.` |
| Find references | `$paper-figures Show me how conference papers draw cooperating branches and alternative routes.` |

A method description is enough to start a framework diagram. For a results plot, supply the data and the comparison of interest.

## Figure references

The [index](skills/paper-figures/references/index.md) links to 47 figures with a design note for each. Architecture, method and results examples come from 21 conference award papers. The agent collection draws on nine dated preprints and technical reports.

| Collection | Figures to compare |
| --- | --- |
| [Architecture](skills/paper-figures/references/index.md#architecture) | A03 separates reused inputs from changing state. A04 enlarges one stage of a network. |
| [Methods](skills/paper-figures/references/index.md#method-overviews) | M14 combines branch outputs. M15 keeps alternative routes separate. |
| [Results](skills/paper-figures/references/index.md#results) | R08 holds the input fixed within each row. R09 holds the prompt fixed within each column. |
| [Agent systems](skills/paper-figures/references/index.md#agent-systems) | E03 puts a revision next to its history. E06 and E07 split the overview and detail across figures. |

Run the following from the installed skill directory. Listing and searching use only the Python 3.10+ standard library.

```sh
cd "${CODEX_HOME:-$HOME/.codex}/skills/paper-figures"
python3 scripts/figures.py --search branch
python3 scripts/figures.py --list
```

To inspect original figures side by side, render selected IDs with PyMuPDF.

```sh
python3 -m pip install "PyMuPDF>=1.24.3"
python3 scripts/figures.py M14 M15
```

Open the printed PNG paths or `selection.html`. The script checks each PDF against the [catalog](skills/paper-figures/references/catalog.json). Use `--offline` for cached PDFs or `--cache DIR` to change the default location, `~/.cache/paper-figures/`. Building `index.html` with `--all` downloads about 260 MB on the first run. A partial render writes `partial.html` and returns a nonzero status.

Original papers and crops stay on your machine. Check the licenses and credit the authors when reusing material.

## Inspect a figure

Open the [local viewer](skills/paper-figures/assets/diagram-check.html) in a browser. Switch between the English and Chinese examples or load your own SVG, PNG, JPEG or WebP to check the main path at thumbnail size and in grayscale.

For a standalone figure PDF, use the same Python environment as the gallery. Set the width to the space the entire PDF page will occupy in the manuscript.

```sh
python3 scripts/proof.py figure.pdf --width-mm 175 --out proof
```

The [proof tool](skills/paper-figures/scripts/proof.py) writes color and grayscale PNGs at 300 dpi plus a thumbnail. It reports effective sizes for extractable text and checks font embedding. Inspect outlined equations and labels visually.

## Maintaining the collection

For A, M and R, verify the main conference Best Paper award (Marr Prize at ICCV) against the official announcement. Exclude nominations, runners-up and track awards. E entries identify the cited preprint or report edition by date. Check the page, figure number and crop against that edition, then update the catalog and both language guides. Run `python3 -B -m unittest discover -s tests -v` at the repository root. PDF proof tests run when PyMuPDF is installed.
