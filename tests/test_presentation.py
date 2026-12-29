"""Check that a portable skill keeps its guides and figure assets in sync."""
from html import escape
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "paper-figures"
sys.path.insert(0, str(SKILL / "scripts"))
import figures


class PresentationTests(unittest.TestCase):
    def test_index_and_gallery(self):
        index = (SKILL / "references" / "index.md").read_text(encoding="utf-8")
        catalog = json.loads(figures.CATALOG.read_text(encoding="utf-8"))
        entries = re.findall(r"^\| ([AMRE]\d+) \| (.*) \|$", index, re.M)
        self.assertCountEqual([key for key, _ in entries], catalog["figures"].keys())
        for key, row in entries:
            with self.subTest(key=key):
                f = catalog["figures"][key]
                paper = catalog["papers"][f["paper"]]
                url = f"{paper['url']}#page={f['page']}"
                label = f"{f['name']} · Fig. {f['figure']}"
                self.assertIn(f"[PNG](../assets/papers/{key}.png)", row)
                self.assertIn(f"[{label}]({url})", row)
                venue = (paper["version_date"] if key.startswith("E")
                         else f"[{paper['conf']}]({paper['award']})")
                self.assertIn(venue, row)
                self.assertIn(f["note_en"], row)
                for lang, code, fields in (
                    ("en", "en", ("heading_en", "note_en")),
                    ("zh", "zh-CN", ("heading", "read", "apply")),
                ):
                    html = figures.gallery([figures.card(key, f, paper, lang)], lang)
                    self.assertIn(f'lang="{code}"', html)
                    self.assertIn(f'id="{key}"', html)
                    self.assertIn(f'src="{key}.png"', html)
                    self.assertIn(f'href="{escape(url)}"', html)
                    for field in fields:
                        self.assertIn(escape(f[field]), html)

    def test_standalone_license(self):
        terms = (ROOT / "LICENSE.md").read_bytes()
        self.assertEqual(terms, (SKILL / "LICENSE.md").read_bytes())
        for path in (ROOT / "README.md", ROOT / "README.zh-CN.md", SKILL / "SKILL.md"):
            with self.subTest(document=path.name):
                self.assertIn("LICENSE.md", path.read_text(encoding="utf-8"))

    def test_portable_links(self):
        # Skill resources must resolve even when installed without the repo.
        for path in [*ROOT.glob("README*.md"), *SKILL.rglob("*.md")]:
            base = SKILL if path.is_relative_to(SKILL) else ROOT
            text = path.read_text(encoding="utf-8")
            links = re.findall(r"\]\(([^)]+)\)", text)
            links.extend(re.findall(r'(?:href|src)="([^"]+)"', text))
            for link in links:
                with self.subTest(document=path.name, link=link):
                    url = urlsplit(link)
                    if url.scheme in ("https", "http"):
                        continue
                    self.assertFalse(url.scheme or url.netloc or Path(url.path).is_absolute())
                    target = (path.parent / unquote(url.path)).resolve() if url.path else path
                    self.assertTrue(target.is_relative_to(base) and target.exists(), target)
                    if url.fragment and target.suffix == ".md":
                        headings = re.findall(r"^#+ +(.+)$", target.read_text(encoding="utf-8"), re.M)
                        anchors = [h.lower().replace(" ", "-") for h in headings]
                        self.assertIn(unquote(url.fragment), anchors)

    def test_portfolio_links(self):
        for path in (ROOT / "README.md", ROOT / "README.zh-CN.md"):
            with self.subTest(page=path.name):
                intro = path.read_text(encoding="utf-8").split("\n## ", 1)[0]
                links = re.findall(r'<a href="([^"]+)"><img src="(skills/[^"]+)"', intro)
                images = ["skills/paper-figures/assets/" + name for name in (
                    "system-architecture.svg", "figure-workflow.svg", "distributions.svg"
                )]
                self.assertEqual(links, [(src, src) for src in images])

    def test_badges(self):
        catalog = json.loads(figures.CATALOG.read_text(encoding="utf-8"))
        for name in ("stars", "figures", "papers"):
            badge = ET.parse(ROOT / "docs" / "badges" / (name + ".svg"))
            count = badge.find(".//{*}text[@id='count']").text
            if name == "stars":
                self.assertRegex(count, r"^[0-9]+$")
            else:
                self.assertEqual(int(count), len(catalog[name]))

        repo = "https://github.com/chienboo/paper-figures"
        for name, section in (("README.md", "#figure-references"), ("README.zh-CN.md", "#论文原图")):
            with self.subTest(page=name):
                intro = (ROOT / name).read_text(encoding="utf-8").split("\n## ", 1)[0]
                links = re.findall(r'<a href="([^"]+)"><img src="docs/badges/(\w+)\.svg"', intro)
                self.assertEqual(links, [
                    (repo + "/stargazers", "stars"),
                    ("skills/paper-figures/references/index.md", "figures"),
                    (section, "papers"),
                ])
                self.assertIn(repo + "/archive/refs/heads/main.zip", intro)

    def test_diagram_assets(self):
        assets = SKILL / "assets"
        viewer = (assets / "diagram-check.html").read_text(encoding="utf-8")
        for guide, filename in (
            ("overview.md", "figure-workflow.svg"),
            ("architecture.md", "system-architecture.svg"),
            ("results.md", "distributions.svg"),
            ("overview.md", "stitching-overview.svg"),
            ("architecture.md", "stitching.svg"),
        ):
            with self.subTest(filename=filename):
                for doc in [ROOT / "README.md", ROOT / "README.zh-CN.md", SKILL / "references" / guide]:
                    self.assertIn(filename, doc.read_text(encoding="utf-8"))
                self.assertIn(f'src="{filename}"', viewer)
                root = ET.parse(assets / filename).getroot()
                self.assertEqual(root.get("{http://www.w3.org/XML/1998/namespace}lang"), "en")
                if filename in ("figure-workflow.svg", "system-architecture.svg", "distributions.svg"):
                    self.assertIsNone(root.find(".//{*}text"))
                    self.assertIsNone(root.find(".//{*}image"))
                else:
                    self.assertIsNotNone(root.find(".//{*}text"))
                self.assertIsNotNone(root.find(".//{*}g[@id]"))
                ids = [n.get("id") for n in root.iter() if "id" in n.attrib]
                self.assertEqual(len(ids), len(set(ids)))
                for ref in root.get("aria-labelledby", "").split():
                    self.assertIn(ref, ids)
                for node in root.iter():
                    for value in node.attrib.values():
                        for ref in re.findall(r"url\(#([^)]+)\)", value):
                            self.assertIn(ref, ids)
                    href = node.get("{http://www.w3.org/1999/xlink}href", node.get("href"))
                    if href:
                        self.assertTrue(href.startswith("#"))
                        self.assertIn(href[1:], ids)

    def test_example_rebuild(self):
        source = ROOT / "examples"
        with tempfile.TemporaryDirectory() as tmp:
            for filename in ("retrieval.py", "ranks.csv"):
                shutil.copyfile(source / filename, Path(tmp) / filename)
            subprocess.run([sys.executable, "retrieval.py"], check=True, cwd=tmp)
            svg = Path(tmp) / "retrieval.svg"
            ET.parse(svg)
            self.assertEqual((source / "retrieval.svg").read_text(), svg.read_text())
