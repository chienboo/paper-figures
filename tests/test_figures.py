"""Offline tests. Run with python3 -m unittest discover -s tests."""
from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from io import BytesIO, StringIO
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import MagicMock, patch

SKILL = Path(__file__).resolve().parents[1] / "skills" / "paper-figures"
sys.path.insert(0, str(SKILL / "scripts"))
import figures


class FigureTests(unittest.TestCase):
    def cli(self, *args):
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            status = figures.main(args)
        return status, out.getvalue(), err.getvalue()

    def test_sources(self):
        catalog = json.loads(figures.CATALOG.read_text(encoding="utf-8"))
        guides = {"A": "architecture", "M": "overview", "R": "results", "E": "agent-systems"}
        sections = {}
        for prefix, guide in guides.items():
            text = (SKILL / "references" / (guide + ".md")).read_text(encoding="utf-8")
            if prefix == "E":
                entries = re.findall(r"^\| (E\d+) · (.+)$", text, re.M)
            else:
                entries = re.findall(r"^### ([AMR]\d+)\s+(.+?)(?=^### |\Z)", text, re.M | re.S)
            expected = [key for key in catalog["figures"] if key.startswith(prefix)]
            self.assertCountEqual([key for key, _ in entries], expected, guide)
            sections.update(entries)
        self.assertEqual(set(catalog["papers"]), {f["paper"] for f in catalog["figures"].values()})
        for key, fig in catalog["figures"].items():
            with self.subTest(key=key):
                paper = catalog["papers"][fig["paper"]]
                text = sections[key]
                url = f"{paper['url']}#page={fig['page']}"
                label = f"{fig['name']} 图 {fig['figure']} · PDF 第 {fig['page']} 页"
                self.assertIn(f"[{label}]({url})", text)
                self.assertRegex(paper["sha256"], r"^[a-f0-9]{64}$")
                self.assertGreater(fig["page"], 0)
                self.assertGreater(fig["figure"], 0)
                if key.startswith("E"):
                    self.assertNotIn("award", paper)
                    self.assertTrue(text.rstrip().endswith(f"| {paper['version_date']} |"))
                else:
                    self.assertEqual(text.splitlines()[0], fig["heading"])
                    award = f"[{paper['conf']} {paper['prize']}]({paper['award']})"
                    self.assertIn(award, text)
                    self.assertIn(fig["read"] + fig["apply"], text)
                left, top, right, bottom = fig["clip"]
                self.assertTrue(0 <= left < right and 0 <= top < bottom)

    @patch.dict(sys.modules, {"pymupdf": None})
    @patch("figures.urlopen")
    def test_search_offline(self, request):
        for query in (
            "a01", "vGgT", "geometry grounded", "cvpr 2025", "Shared BackBone",
            "共享主干", "一个长框", "运算范围", "TRACK EACH VIEW",
        ):
            with self.subTest(query=query):
                status, out, err = self.cli("--search", query)
                self.assertEqual(status, 0, err)
                self.assertIn("A01  ", out)
        status, out, err = self.cli("m05", "e02", "--search", "vggt", "--list", "--lang", "zh")
        self.assertEqual(status, 0, err)
        self.assertEqual([line.split()[0] for line in out.splitlines()], ["M05"])
        self.assertIn("图 1", out)
        status, out, err = self.cli("E02", "--search", "vggt")
        self.assertNotEqual(status, 0)
        self.assertEqual(out, "")
        self.assertIn("vggt", err)
        request.assert_not_called()

    def test_failed_render_preserves_gallery(self):
        def missing_pdf(path, paper, offline):
            if path.stem == "vggt":
                raise FileNotFoundError("missing PDF")
            return b"test"

        pdf = MagicMock()
        pdf.Rect.return_value.is_empty = False
        with patch.dict(sys.modules, {"pymupdf": pdf}), patch("figures.paper_bytes") as read:
            for ids, filename in [(("--all",), "index.html"), (("A01", "A02"), "selection.html")]:
                with self.subTest(filename=filename), TemporaryDirectory() as folder:
                    args = (*ids, "--offline", "--cache", folder)
                    gallery = Path(folder) / filename
                    partial = Path(folder) / "partial.html"
                    read.side_effect = None
                    status, _, err = self.cli(*args)
                    self.assertEqual(status, 0, err)
                    complete = gallery.read_text(encoding="utf-8")
                    self.assertIn('id="A01"', complete)
                    self.assertFalse(partial.exists())

                    read.side_effect = missing_pdf
                    status, out, err = self.cli(*args)
                    self.assertNotEqual(status, 0)
                    self.assertIn("missing PDF", err)
                    self.assertIn(str(partial), out)
                    html = partial.read_text(encoding="utf-8")
                    self.assertNotIn('id="A01"', html)
                    self.assertIn('id="A02"', html)
                    self.assertEqual(gallery.read_text(encoding="utf-8"), complete)

                    read.side_effect = FileNotFoundError("no PDFs")
                    status, out, _ = self.cli(*args)
                    self.assertNotEqual(status, 0)
                    self.assertEqual(out, "")
                    self.assertEqual(gallery.read_text(encoding="utf-8"), complete)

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
