# FigCraft

A Codex skill for drawing research figures from code, data, and drafts.

[Install](#install) · [Figure index](skills/paper-figures/references/index.md) · [简体中文](README.zh-CN.md)

[![Two-stage retrieval, the change in document order for one query, and recall at five cutoffs.](examples/retrieval.png)](examples/retrieval.svg)

**Figure 1. What changes when you rerank the same five documents?** For query Q07, the relevant document moves from third to first. Across 20 synthetic queries, the first result is correct for 9 queries after reranking, up from 5. Recall at five stays the same because the candidate set never changes.

[Editable SVG](examples/retrieval.svg) · [Source code](examples/retrieval.py) · [Sample data](examples/ranks.csv)

## Install

Ask Codex to install the skill from a GitHub account with read access.

```text
Use $skill-installer to install
skills/paper-figures from the repo
chienboo/paper-figures on GitHub.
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

## Try it

Start a new Codex conversation in your project.

```text
$paper-figures Read the retrieval code.
Trace a query through both rankers.
Keep the SVG labels editable.
```

```text
$paper-figures Pair runs by query ID.
Show which queries lost ground even
if the average improved. Save the
plotting script alongside the PDF.
```

## Figure references

The [index](skills/paper-figures/references/index.md) covers 47 figures from 30 papers. Each entry links to the relevant PDF page and points out one design choice worth studying.

| Collection | A place to start |
| --- | --- |
| [Architecture · 10](skills/paper-figures/references/index.md#architecture) | VGGT follows several inputs through a shared backbone. |
| [Methods · 15](skills/paper-figures/references/index.md#method-overviews) | BrickGPT shows a failed step and its correction. |
| [Results · 10](skills/paper-figures/references/index.md#results) | D4RT compares speed and accuracy across scales. |
| [Agent systems · 12](skills/paper-figures/references/index.md#agent-systems) | Skill∞ places a single revision next to its history. |

The first three collections feature 21 award-winning conference papers. The agent collection covers nine preprints and technical reports.

<details>
<summary>View source figures side by side</summary>

From the installed skill directory, list the entries or select a few by ID. Rendering requires Python 3.10+ and PyMuPDF. Listing the entries works offline with the standard library.

```sh
cd "${CODEX_HOME:-$HOME/.codex}/skills/paper-figures"
python3 scripts/figures.py --list
python3 -m pip install "PyMuPDF>=1.24.3"
python3 scripts/figures.py E01 E02 E03
```

The script prints the paths to the PNG files and a local HTML comparison. It checks each PDF against the [catalog](skills/paper-figures/references/catalog.json) before rendering. Use `--offline` for cached PDFs or `--cache DIR` to change the default location, `~/.cache/paper-figures`. Fetching all 47 examples with `--all` takes about 260 MB on the first run.

The original papers and their figures stay on your machine. Check the original licenses and credit the authors when reusing material.

</details>
