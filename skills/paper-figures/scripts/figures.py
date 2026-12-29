#!/usr/bin/env python3
"""Browse bundled paper figures offline or render them from the cited PDFs."""

import argparse
from hashlib import sha256
from html import escape
from http.client import HTTPException
import json
from os.path import relpath
from pathlib import Path
import sys
from time import sleep
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

SKILL = Path(__file__).resolve().parents[1]
CATALOG = SKILL / "references" / "catalog.json"
BUNDLED = SKILL / "assets" / "papers"
CACHE = Path.home() / ".cache" / "paper-figures"
LIMIT = 80 * 1024 * 1024


def download(url):
    request = Request(url, headers={
        "User-Agent": "paper-figures/1.0 (+https://github.com/chienboo/paper-figures)"
    })
    for attempt in range(3):
        try:
            with urlopen(request, timeout=60) as response:
                size = response.headers.get("Content-Length")
                data = response.read(LIMIT + 1)
            if len(data) > LIMIT:
                raise ValueError("Download exceeds 80 MiB. Check the source edition.")
            if size and len(data) != int(size):
                raise OSError(f"Incomplete PDF. Received {len(data)} of {size} bytes.")
            return data
        except (OSError, HTTPException) as exc:
            if attempt == 2 or (isinstance(exc, HTTPError) and exc.code < 500):
                raise
            sleep(2 ** attempt)


def paper_bytes(path, paper, offline):
    cached = path.is_file()
    if cached:
        data = path.read_bytes()
    elif offline:
        raise FileNotFoundError(f"No cached PDF at {path}")
    else:
        data = download(paper["url"])
    if sha256(data).hexdigest() != paper["sha256"]:
        raise ValueError(f"PDF differs from the cited edition. Check the source and {path}")
    if not cached:
        path.write_bytes(data)
    return data


def caption(figure, lang):
    if lang == "zh":
        return f"{figure['name']} · 图 {figure['figure']} · PDF 第 {figure['page']} 页"
    return f"{figure['name']} · Fig. {figure['figure']} · PDF p. {figure['page']}"


def card(key, figure, paper, lang="en", src=None):
    src = escape(src or f"{key}.png")
    url = escape(paper["url"]) + "#page=" + str(figure["page"])
    label = caption(figure, lang)
    if lang == "zh":
        title = figure["heading"]
        note = f"<p>{escape(figure['read'])}</p><p><b>画法　</b>{escape(figure['apply'])}</p>"
    else:
        title = figure["heading_en"]
        note = f"<p>{escape(figure['note_en'])}</p>"
    attribution = escape(paper.get("conf", "") + " " + paper.get("prize", ""))
    if "award" in paper:
        source = f'<a href="{escape(paper["award"])}">{attribution}</a>'
    else:
        source = "arXiv · " + escape(paper["version_date"])
    return f"""<article id="{key}">
        <small>{key}　/　{source}</small>
        <h2>{escape(title)}</h2>
        <a href="{src}"><img src="{src}" alt="{escape(label)}"></a>
        <p><a href="{url}">{escape(label)} ↗</a></p>
        {note}
    </article>"""


def gallery_filters(groups, lang):
    label, all_label = ("按构图目的筛选", "全部") if lang == "zh" else ("Filter by purpose", "All")
    buttons = [f'<button aria-pressed="true" data-ids="">{all_label}</button>']
    for group in groups:
        name = next(term for term in group["terms"] if term.isascii() == (lang == "en"))
        ids = escape(" ".join(group["figures"]))
        buttons.append(f'<button aria-pressed="false" data-ids="{ids}">{escape(name.capitalize())}</button>')
    return f'<nav hidden aria-label="{label}">{" ".join(buttons)}</nav>' + """
<script>
const filters = document.querySelector('nav');
for (const button of filters.querySelectorAll('button')) {
  button.onclick = () => {
    filters.querySelector('[aria-pressed=true]').setAttribute('aria-pressed', 'false');
    button.setAttribute('aria-pressed', 'true');
    const ids = button.dataset.ids.split(' ');
    for (const card of document.querySelectorAll('article')) {
      card.hidden = !!button.dataset.ids && !ids.includes(card.id);
    }
  };
}
filters.hidden = false;
</script>"""


def gallery(cards, lang="en", groups=()):
    if lang == "zh":
        code = "zh-CN"
        title = "FigCraft · 论文绘图参考"
        note = "点击图片查看原图。图例供本机学习，版权归相应作者及权利人。"
    else:
        code = "en"
        title = "FigCraft · Figure references"
        note = "Select a figure to enlarge it. Original figures belong to their respective rights holders."
    styles = """
body{font:16px/1.7 system-ui,sans-serif;color:#152f41;background:#f4f6f6;margin:3vw}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,520px),1fr));gap:20px}
article{background:white;border:1px solid #c8d6d9;border-radius:8px;padding:20px;min-width:0}
img{width:100%;aspect-ratio:1.75;object-fit:contain;cursor:zoom-in}
h2,p{margin:.4em 0} a,b,small{color:#00675a}a{text-underline-offset:.2em}
nav{margin:1em 0} button{font:inherit;font-size:.92em;padding:.25em .7em;margin:.2em 0;
color:#00675a;background:white;border:1px solid #c8d6d9;border-radius:6px;cursor:pointer}
button:hover{border-color:#00675a} button[aria-pressed=true]{color:white;background:#00675a}
"""
    body = "\n".join(cards)
    filters = gallery_filters(groups, lang) if groups else ""
    return f"""<!doctype html><html lang="{code}"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{styles}</style>
<h1>{title}</h1><p>{note}</p>{filters}<main>{body}</main></html>
"""


def matches(query, key, catalog):
    if any(query in group["terms"] and key in group["figures"] for group in catalog["search_groups"]):
        return True
    figure = catalog["figures"][key]
    paper = catalog["papers"][figure["paper"]]
    fields = (
        key, figure["name"], paper["title"], paper.get("conf", ""),
        figure["heading"], figure["read"], figure["apply"],
        figure["heading_en"], figure["note_en"],
    )
    return any(query in value.casefold() for value in fields)


def bundled_images(keys):
    for key in keys:
        image = BUNDLED / f"{key}.png"
        try:
            with image.open("rb") as stream:
                if stream.read(8) != b"\x89PNG\r\n\x1a\n":
                    raise ValueError("Invalid PNG header")
        except (OSError, ValueError) as exc:
            print(f"{image}: {exc}", file=sys.stderr)
            continue
        yield key, image


def pdf_images(keys, catalog, cache, offline, pymupdf):
    figures = catalog["figures"]
    papers = cache / "papers"
    papers.mkdir(parents=True, exist_ok=True)
    groups = {}
    for key in keys:
        groups.setdefault(figures[key]["paper"], []).append(key)
    for name, group in groups.items():
        paper = catalog["papers"][name]
        try:
            data = paper_bytes(papers / (name + ".pdf"), paper, offline)
            with pymupdf.open(stream=data, filetype="pdf") as doc:
                for key in group:
                    f = figures[key]
                    page = doc[f["page"] - 1]
                    clip = pymupdf.Rect(f["clip"])
                    if clip.is_empty or not page.rect.contains(clip):
                        raise ValueError(f"{key} crop falls outside the page")
                    image = cache / (key + ".png")
                    page.get_pixmap(matrix=pymupdf.Matrix(4, 4), clip=clip).save(str(image))
                    yield key, image
        except (OSError, HTTPException, RuntimeError, ValueError, IndexError) as exc:
            print(f"{', '.join(group)} · {exc} · {paper['url']}", file=sys.stderr)


def main(argv=None):
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    figures = catalog["figures"]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*", type=str.upper, help="Figure IDs, e.g. E03 M11")
    parser.add_argument("--list", action="store_true", help="List figures and sources offline")
    parser.add_argument(
        "--search", metavar="QUERY",
        help="Search offline by diagram type (e.g. workflow, 系统架构) or a substring in IDs, "
             "papers, conferences or bilingual notes",
    )
    parser.add_argument("--all", action="store_true", help="Select all figures")
    parser.add_argument("--from-pdf", action="store_true", help="Render from cited PDFs instead of bundled PNGs")
    parser.add_argument("--offline", action="store_true", help="Use cached PDFs only with --from-pdf")
    parser.add_argument("--cache", type=Path, default=CACHE, help=f"Cache directory (default {CACHE})")
    parser.add_argument("--lang", choices=("en", "zh"), default="en", help="Language of the list and gallery")
    args = parser.parse_args(argv)
    if args.ids and args.all:
        parser.error("Choose specific IDs or --all")
    if not (args.ids or args.list or args.all) and args.search is None:
        parser.error("Specify figure IDs or use --list or --search to browse")
    keys = list(dict.fromkeys(args.ids or figures))
    for key in keys:
        if key not in figures:
            parser.error(f"Unknown figure {key}. Use --list to browse.")
    if args.search is not None:
        query = args.search.strip().casefold()
        if not query:
            parser.error("--search requires a nonempty query")
        keys = [key for key in keys if matches(query, key, catalog)]
        if not keys:
            if args.lang == "zh":
                message = f"未找到匹配“{args.search}”的图例。可用 --list 查看全部图例。"
            else:
                message = f"No figures match {args.search!r}. Use --list to browse."
            print(message, file=sys.stderr)
            return 1
    if args.list or args.search is not None:
        for key in keys:
            f = figures[key]
            url = catalog["papers"][f["paper"]]["url"]
            heading = f["heading"] if args.lang == "zh" else f["heading_en"]
            print(f"{key}  {heading} · {caption(f, args.lang)}  {url}#page={f['page']}")
        return 0

    cache = args.cache.expanduser().resolve()
    if args.from_pdf:
        if cache == BUNDLED.resolve():
            parser.error("Choose a cache outside the bundled images directory")
        try:
            import pymupdf
        except ImportError:
            parser.error('--from-pdf requires PyMuPDF. Run python3 -m pip install "PyMuPDF>=1.24.3"')
        images = pdf_images(keys, catalog, cache, args.offline, pymupdf)
    else:
        images = bundled_images(keys)
    cache.mkdir(parents=True, exist_ok=True)
    cards = {}
    for key, image in images:
        figure = figures[key]
        src = quote(Path(relpath(image, cache)).as_posix())
        cards[key] = card(key, figure, catalog["papers"][figure["paper"]], args.lang, src)
        print(image, flush=True)
    complete = len(cards) == len(keys)
    if cards:
        filename = "index.html" if args.all else "selection.html"
        path = cache / (filename if complete else "partial.html")
        groups = catalog["search_groups"] if args.all and complete else ()
        html = gallery([cards[k] for k in keys if k in cards], args.lang, groups)
        path.write_text(html, encoding="utf-8")
        print(path)
    return int(not complete)


if __name__ == "__main__":
    sys.exit(main())
