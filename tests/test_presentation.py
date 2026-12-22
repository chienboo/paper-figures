"""Check localized previews and the reproducible README example offline."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "paper-figures"
sys.path.insert(0, str(SKILL / "scripts"))
import figures


class PresentationTests(unittest.TestCase):
    def test_index_and_gallery(self):
        index = (SKILL / "references" / "index.md").read_text(encoding="utf-8")
        catalog = json.loads(figures.CATALOG.read_text(encoding="utf-8"))
        for key, f in catalog["figures"].items():
            with self.subTest(key=key):
                paper = catalog["papers"][f["paper"]]
                self.assertIn(f"| {key} |", index)
                self.assertIn(paper["url"] + "#page=" + str(f["page"]), index)
                en = figures.gallery([figures.card(key, f, paper)])
                zh = figures.gallery([figures.card(key, f, paper, "zh")], "zh")
                self.assertIn('lang="en"', en)
                self.assertIn('lang="zh-CN"', zh)
                self.assertIn(f["heading_en"], en)
                self.assertIn(f["heading"], zh)
                self.assertIn(f["note_en"], index)
                self.assertIn(f["note_en"], en)

    def test_example_rebuild(self):
        source = ROOT / "examples"
        with tempfile.TemporaryDirectory() as tmp:
            for filename in ("retrieval.py", "ranks.csv"):
                shutil.copyfile(source / filename, Path(tmp) / filename)
            subprocess.run([sys.executable, "retrieval.py"], check=True, cwd=tmp)
            svg = Path(tmp) / "retrieval.svg"
            ET.parse(svg)
            self.assertEqual((source / "retrieval.svg").read_text(), svg.read_text())
