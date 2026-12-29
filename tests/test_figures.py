"""Offline tests. Run with python3 -m unittest discover -s tests."""
from base64 import b64decode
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
from urllib.parse import unquote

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
        self.assertEqual({p.name for p in figures.BUNDLED.glob("*.png")},
                         {f"{key}.png" for key in catalog["figures"]})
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
    def test_search_by_purpose(self, request):
        catalog = json.loads(figures.CATALOG.read_text(encoding="utf-8"))
        covered = set()
        for group in catalog["search_groups"]:
            covered.update(group["figures"])
            self.assertEqual(len(set(group["figures"])), len(group["figures"]))
            for term in group["terms"]:
                with self.subTest(term=term):
                    status, out, err = self.cli("--search", term.upper())
                    self.assertEqual(status, 0, err)
                    self.assertTrue(set(group["figures"]) <= {line.split()[0] for line in out.splitlines()})
        self.assertEqual(covered, set(catalog["figures"]))
        for term in ("系统架构", "System Architecture"):
            status, out, err = self.cli("M11", "A04", "E07", "E06", "--search", term)
            self.assertEqual(status, 0, err)
            self.assertEqual([line.split()[0] for line in out.splitlines()], ["M11", "E07", "E06"])
        request.assert_not_called()

    def test_gallery_filters(self):
        groups = json.loads(figures.CATALOG.read_text(encoding="utf-8"))["search_groups"]
        for lang, label, first in (("zh", "全部", "系统架构"), ("en", "All", "System architecture")):
            html = figures.gallery([], lang, groups)
            self.assertIn('<nav hidden', html)
            self.assertIn(f'<button aria-pressed="true" data-ids="">{label}</button>', html)
            buttons = re.findall(r'<button aria-pressed="false" data-ids="([^"]+)">([^<]+)</button>', html)
            self.assertEqual(buttons[0][1], first)
            self.assertEqual([ids.split() for ids, _ in buttons], [g["figures"] for g in groups])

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

    @patch.dict(sys.modules, {"pymupdf": None})
    @patch("figures.urlopen")
    def test_bundled_gallery(self, request):
        # Use a synthetic 1-by-1 PNG for all image reads.
        png = b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII=")
        keys = json.loads(figures.CATALOG.read_text(encoding="utf-8"))["figures"]
        with TemporaryDirectory() as folder:
            source = Path(folder).resolve() / "bundled #图"
            source.mkdir()
            for key in keys:
                (source / f"{key}.png").write_bytes(png)
            cache = Path(folder).resolve() / "output"
            cache.mkdir()
            existing = cache / "A01.png"
            existing.write_bytes(b"user image")
            with patch.object(figures, "BUNDLED", source):
                for args, name, order in (
                    (("M14", "A01", "m14"), "selection.html", ["M14", "A01"]),
                    (("--all", "--offline"), "index.html", list(keys)),
                ):
                    with self.subTest(name=name):
                        status, out, err = self.cli(*args, "--lang", "zh", "--cache", str(cache))
                        self.assertEqual(status, 0, err)
                        gallery = cache / name
                        expected = [source / f"{key}.png" for key in order]
                        self.assertEqual(out.splitlines(), list(map(str, [*expected, gallery])))
                        html = gallery.read_text(encoding="utf-8")
                        self.assertIn('lang="zh-CN"', html)
                        self.assertEqual('<nav hidden' in html, "--all" in args)
                        links = re.findall(r'<a href="([^"]+)"><img src="([^"]+)"', html)
                        self.assertTrue(all(a == b and not Path(a).is_absolute() for a, b in links))
                        self.assertEqual([(cache / unquote(a)).resolve() for a, _ in links], expected)
                self.assertEqual(existing.read_bytes(), b"user image")
                self.assertFalse((cache / "papers").exists())

                # Missing sources cannot be silently replaced by old cached images.
                (source / "A01.png").unlink()
                status, out, err = self.cli("--all", "--cache", str(cache))
                self.assertNotEqual(status, 0)
                self.assertIn("A01.png", err)
                self.assertIn("partial.html", out)
                self.assertNotIn('id="A01"', (cache / "partial.html").read_text(encoding="utf-8"))
                self.assertEqual((cache / "index.html").read_text(encoding="utf-8"), html)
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
                    args = (*ids, "--from-pdf", "--offline", "--cache", folder)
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
