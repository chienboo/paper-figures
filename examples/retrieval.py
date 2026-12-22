"""Rebuild retrieval.svg from synthetic ranks. Python 3.10+, standard library only."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
with (HERE / "ranks.csv").open(encoding="utf-8", newline="") as data:
    rows = list(csv.DictReader(data))

# One relevant document per query, always in the first five candidates.
before = [int(row["initial_rank"]) for row in rows]
after = [int(row["final_rank"]) for row in rows]
assert rows and all(1 <= v <= 5 for v in before + after)
assert len({row["query"] for row in rows}) == len(rows)
example = next(row for row in rows if row["query"] == "Q07")
order = [3, 1, 5, 2, 4]  # candidate IDs in final order for Q07
focus = int(example["initial_rank"])
assert order.index(focus) + 1 == int(example["final_rank"])

ink, blue, red, gray = "#1b262e", "#145c78", "#c0441d", "#64717c"
parts = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="462"
 viewBox="0 0 1500 462" font-family="Arial, Helvetica, DejaVu Sans, sans-serif"
 font-size="24" fill="#1b262e">
<title>Two-stage retrieval on synthetic queries</title>
<desc>A retriever selects five documents. For Q07 the relevant document moves
from third to first. Recall is the fraction of queries with a hit in the top k.</desc>
<defs>
  <marker id="tip" viewBox="0 0 10 10" markerWidth="5" markerHeight="5"
          orient="auto" refX="9" refY="5"><path d="M0 0L10 5 0 10Z" fill="#364351"/></marker>
</defs>
<rect width="1500" height="462" fill="white"/>
<path d="M25 10H1475 M25 451H1475" stroke="#152933" stroke-width="2"/>
<path d="M484 36V427 M962 36V427" stroke="#d3d8da" stroke-width="1.5"/>''']
add = parts.append


def text(x, y, label, size=24, color=ink, align="middle", attrs=""):
    add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
        f'text-anchor="{align}" {attrs}>{label}</text>')


def arrow(d):
    add(f'<path d="{d}" fill="none" stroke="#364351" stroke-width="3" marker-end="url(#tip)"/>')


def block(y, label, color, fill):
    add(f'<rect x="121" y="{y}" width="250" height="58" rx="4" '
        f'fill="{fill}" stroke="{color}" stroke-width="2.5"/>')
    text(246, y + 38, label, 26, color, attrs='font-weight="bold"')


def heading(x, letter, title):
    serif = 'font-family="STIXGeneral, Times New Roman, serif" font-weight="bold"'
    text(x, 63, letter, 35, ink, "start", serif + ' font-style="italic"')
    text(x + 44, 63, title, 34, ink, "start", serif)


add('<g id="architecture">')
heading(38, "a", "Two-stage retrieval")
text(123, 123, "Query")
text(352, 123, "Index")
arrow("M123 137V154H192V178")
arrow("M352 137V154H300V178")
arrow("M123 154H63V342H115")
block(182, "Retriever", blue, "#ecf4f6")
arrow("M246 241V308")
text(267, 284, "Top 5", 23, gray, "start")
block(313, "Reranker", red, "#fff1e9")
arrow("M246 372V398")
text(246, 428, "Ranked documents")
add('</g>')

add('<g id="query-Q07">')
heading(517, "b", "Document order for Q07")
text(582, 123, "Initial", 24, blue)
text(863, 123, "Reranked", 24, red)
for doc in [n for n in range(1, 6) if n != focus] + [focus]:
    y0, y1 = 165 + 52 * (doc - 1), 165 + 52 * order.index(doc)
    line, weight = (red, 7) if doc == focus else ("#a9b5bd", 3)
    d = f"M600 {y0}C707 {y0} 737 {y1} 845 {y1}"
    if doc == focus:
        add(f'<path d="{d}" stroke="white" stroke-width="16" fill="none"/>')
    add(f'<path d="{d}" stroke="{line}" stroke-width="{weight}" fill="none"/>')
    for x, y, offset in [(600, y0, -36), (845, y1, 36)]:
        add(f'<circle cx="{x}" cy="{y}" r="7" fill="{line}"/>')
        text(x + offset, y + 8, f"D{doc}", 23, red if doc == focus else ink,
             attrs='font-weight="bold"' if doc == focus else "")
text(723, 428, f"D{focus} is the relevant document", 23, red)
add('</g>')

add('<g id="recall">')
heading(996, "c", "Recall at k")
x0, dx = 1084, 91
for tick in range(0, 101, 25):
    y = 373 - tick * 2.24
    add(f'<path d="M{x0} {y:g}h364" stroke="#d0d7da" stroke-width="1.5"/>')
    text(x0 - 17, y + 8, f"{tick}%", 21, gray, "end")
for k in range(1, 6):
    text(x0 + (k - 1) * dx, 405, k, 22)
text(1266, 434, "Cutoff k", 22)


def symbol(x, y, color):
    if color == blue:
        add(f'<circle cx="{x}" cy="{y}" r="8" fill="{color}"/>')
    else:
        add(f'<path d="M{x} {y}m0 -10 10 10 -10 10 -10 -10Z" fill="{color}"/>')


for ranks, color, label, start in [(before, blue, "Initial", 1040), (after, red, "Reranked", 1228)]:
    dash = 'stroke-dasharray="10 6"' if color == blue else ""
    recall = [sum(r <= k for r in ranks) / len(ranks) for k in range(1, 6)]
    points = [(x0 + dx * j, round(373 - 224 * rate, 2)) for j, rate in enumerate(recall)]
    coords = " ".join(f"{x},{y}" for x, y in points)
    add(f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="4" {dash}/>')
    add(f'<path d="M{start} 112h48" stroke="{color}" stroke-width="4" {dash}/>')
    symbol(start + 24, 112, color)
    text(start + 60, 120, label, 23, color, "start")
    for x, y in points:
        symbol(x, y, color)
    off_x, off_y = (20, 23) if color == blue else (-8, -34)
    text(x0 + off_x, points[0][1] + off_y, f"{recall[0]:.0%}", 21, color, "start")
add('</g>\n</svg>')
(HERE / "retrieval.svg").write_text("\n".join(parts) + "\n", encoding="utf-8")
