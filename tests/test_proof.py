"""Render local, synthetic PDF pages. No system fonts or network required."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "paper-figures" / "scripts"))
import proof

try:
    import pymupdf as pdf
except ImportError:
    pdf = None


@unittest.skipUnless(pdf, "Proof rendering needs PyMuPDF")
class ProofTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name) / "previews"
        self.source = Path(folder.name) / "figure.pdf"
        with pdf.open() as doc:
            page = doc.new_page(width=144, height=72)
            page.insert_text((15, 30), "Draft", fontsize=10)
            page.insert_font(fontname="included", fontbuffer=pdf.Font("helv").buffer)
            page.insert_text((15, 48), "Report", fontsize=14, fontname="included")
            doc.new_page(width=72, height=144).set_rotation(90)
            doc.new_page(width=5, height=1000)
            doc.save(str(self.source))

    def render(self, width="25.4", page="1"):
        log = StringIO()
        with redirect_stdout(log):
            proof.main([str(self.source), "--width-mm", width, "--out", str(self.out), "--page", page])
        return log.getvalue()

    def test_scale_color_and_fonts(self):
        # A 2-inch page printed at 1 inch halves both original font sizes.
        log = self.render()
        self.assertIn("5.00–7.00 pt", log)
        self.assertIn("(Helvetica): not embedded", log)
        self.assertIn(": embedded", log)
        for name, channels in (("proof", 3), ("gray", 1)):
            image = pdf.Pixmap(str(self.out / (name + ".png")))
            self.assertEqual((image.width, image.height, image.n), (300, 150, channels))
            self.assertEqual((image.xres, image.yres), (300, 300))
        thumb = pdf.Pixmap(str(self.out / "thumb.png"))
        self.assertEqual((thumb.width, thumb.height, thumb.n), (360, 180, 3))

    def test_rotated_page_without_text(self):
        log = self.render(page="2")
        self.assertIn("No extractable text", log)
        image = pdf.Pixmap(str(self.out / "proof.png"))
        self.assertEqual((image.width, image.height), (300, 150))

    def test_invalid_input_creates_no_previews(self):
        invalid = [(w, "1") for w in ("-1", "0", "nan", "inf", "1e300", "1200")]
        invalid.extend([("25.4", "0"), ("25.4", "4"), ("1", "3")])
        for width, page in invalid:
            with self.subTest(width=width, page=page), redirect_stderr(StringIO()):
                with self.assertRaises(SystemExit) as error:
                    self.render(width, page)
                self.assertEqual(error.exception.code, 2)
                self.assertFalse(self.out.exists())


if __name__ == "__main__":
    unittest.main()
