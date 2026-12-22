"""Offline tests. Run with python3 -m unittest discover -s tests."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

SKILL = Path(__file__).resolve().parents[1] / "skills" / "paper-figures"
sys.path.insert(0, str(SKILL / "scripts"))
import figures


class FigureTests(unittest.TestCase):
    def test_sources(self):
        catalog = json.loads(figures.CATALOG.read_text(encoding="utf-8"))
        guides = {"A": "architecture", "M": "overview", "R": "results", "E": "agent-systems"}
        self.assertEqual(len(catalog["papers"]), 30)
        self.assertEqual(len(catalog["figures"]), 47)
        for key, fig in catalog["figures"].items():
            with self.subTest(key=key):
                paper = catalog["papers"][fig["paper"]]
                guide = SKILL / "references" / (guides[key[0]] + ".md")
                text = guide.read_text(encoding="utf-8")
                self.assertIn(key, text)
                self.assertIn(paper["url"] + "#page=" + str(fig["page"]), text)
                self.assertRegex(paper["sha256"], r"^[a-f0-9]{64}$")
                if key.startswith("E"):
                    self.assertNotIn("award", paper)
                else:
                    self.assertIn(paper["award"], text)
                left, top, right, bottom = fig["clip"]
                self.assertTrue(0 <= left < right and 0 <= top < bottom)

    @patch("figures.urlopen")
    def test_offline_cache(self, request):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "example.pdf"
            paper = {"sha256": sha256(b"expected").hexdigest()}
            with self.assertRaises(FileNotFoundError):
                figures.paper_bytes(path, paper, offline=True)
            path.write_bytes(b"wrong")
            with self.assertRaises(ValueError):
                figures.paper_bytes(path, paper, offline=True)
            path.write_bytes(b"expected")
            self.assertEqual(figures.paper_bytes(path, paper, offline=True), b"expected")
        request.assert_not_called()

    @patch("figures.sleep")
    @patch("figures.urlopen")
    def test_short_transfer(self, request, sleep):
        short, full = BytesIO(b"part"), BytesIO(b"complete")
        short.headers = full.headers = {"Content-Length": "8"}
        request.side_effect = [short, full]
        self.assertEqual(figures.download("https://example.org/test.pdf"), b"complete")
        self.assertEqual(request.call_count, 2)
        sleep.assert_called_once()


if __name__ == "__main__":
    unittest.main()
