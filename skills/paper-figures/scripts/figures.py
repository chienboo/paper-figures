#!/usr/bin/env python3
"""Render selected paper figures from the cited PDF editions for local study."""

import argparse
from hashlib import sha256
from html import escape
from http.client import HTTPException
import json
from pathlib import Path
import sys
from time import sleep
from urllib.error import HTTPError
from urllib.request import Request, urlopen

CATALOG = Path(__file__).resolve().parents[1] / "references" / "catalog.json"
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
                raise ValueError("单篇下载超过 80 MiB，请手动核对论文版本")
            if size and len(data) != int(size):
                raise OSError(f"下载不完整，已收到 {len(data)} / {size} 字节")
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
        raise FileNotFoundError(f"缓存中缺少 {path}")
    else:
        data = download(paper["url"])
    if sha256(data).hexdigest() != paper["sha256"]:
        raise ValueError(f"PDF 与标注版本不一致，请核对来源和缓存 {path}")
    if not cached:
        path.write_bytes(data)
    return data


def card(key, figure, paper):
    url = escape(paper["url"]) + "#page=" + str(figure["page"])
    label = f"{figure['name']} · 图 {figure['figure']} · PDF 第 {figure['page']} 页"
    attribution = escape(paper.get("conf", "") + " " + paper.get("prize", ""))
    if "award" in paper:
        source = f'<a href="{escape(paper["award"])}">{attribution}</a>'
    else:
        source = "arXiv · " + escape(paper["version_date"])
    return f"""<article id="{key}">
        <small>{key}　/　{source}</small>
        <h2>{escape(figure['heading'])}</h2>
        <a href="{key}.png"><img src="{key}.png" alt="{escape(label)}"></a>
        <p><a href="{url}">{escape(label)} ↗</a></p>
        <p>{escape(figure['read'])}</p>
        <p><b>画法　</b>{escape(figure['apply'])}</p>
    </article>"""


def gallery(cards):
    return """<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>论文绘图参考</title><style>
body{font:16px/1.7 system-ui,sans-serif;color:#152f41;background:#f4f6f6;margin:3vw}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,520px),1fr));gap:20px}
article{background:white;border:1px solid #c8d6d9;border-radius:8px;padding:20px;min-width:0}
img{width:100%;aspect-ratio:1.75;object-fit:contain;cursor:zoom-in}
h2,p{margin:.4em 0} a,b,small{color:#00675a}a{text-underline-offset:.2em}
</style><h1>论文绘图参考</h1><p>点击图片查看原图。图例供本机学习，版权归相应作者及权利人。</p>
<main>""" + "\n".join(cards) + "</main></html>\n"


def main():
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    figures = catalog["figures"]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*", type=str.upper, help="图例编号，如 E03 M11")
    parser.add_argument("--list", action="store_true", help="列出图号和来源，无需联网")
    parser.add_argument("--all", action="store_true", help="选择全部图例")
    parser.add_argument("--offline", action="store_true", help="只读取已缓存的论文")
    parser.add_argument("--cache", type=Path, default=CACHE, help=f"缓存目录，默认 {CACHE}")
    args = parser.parse_args()
    if args.ids and args.all:
        parser.error("请使用图例编号或 --all 选择图例")
    if not (args.ids or args.list or args.all):
        parser.error("请提供图例编号，或用 --list 查看清单")
    keys = list(dict.fromkeys(args.ids or figures))
    for key in keys:
        if key not in figures:
            parser.error(f"未知图例 {key}，可用 --list 查看清单")
    if args.list:
        for key in keys:
            f = figures[key]
            url = catalog["papers"][f["paper"]]["url"]
            print(f"{key}  {f['heading']} · {f['name']} 图 {f['figure']}  {url}#page={f['page']}")
        return 0

    try:
        import pymupdf
    except ImportError:
        parser.error('渲染需要 PyMuPDF，请运行 python3 -m pip install "PyMuPDF>=1.24.3"')

    cache = args.cache.expanduser().resolve()
    papers = cache / "papers"
    papers.mkdir(parents=True, exist_ok=True)
    cards = {}
    groups = {}
    for key in keys:
        groups.setdefault(figures[key]["paper"], []).append(key)
    for name, group in groups.items():
        paper = catalog["papers"][name]
        try:
            data = paper_bytes(papers / (name + ".pdf"), paper, args.offline)
            with pymupdf.open(stream=data, filetype="pdf") as doc:
                for key in group:
                    f = figures[key]
                    page = doc[f["page"] - 1]
                    clip = pymupdf.Rect(f["clip"])
                    if clip.is_empty or not page.rect.contains(clip):
                        raise ValueError(f"{key} 裁剪区域超出页面")
                    image = cache / (key + ".png")
                    page.get_pixmap(matrix=pymupdf.Matrix(4, 4), clip=clip).save(str(image))
                    cards[key] = card(key, f, paper)
                    print(image, flush=True)
        except (OSError, HTTPException, RuntimeError, ValueError, IndexError) as exc:
            print(f"{', '.join(group)} · {exc} · {paper['url']}", file=sys.stderr)
    if cards:
        path = cache / ("index.html" if args.all else "selection.html")
        html = gallery([cards[k] for k in keys if k in cards])
        path.write_text(html, encoding="utf-8")
        print(path)
    return int(len(cards) != len(keys))


if __name__ == "__main__":
    sys.exit(main())
