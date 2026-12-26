#!/usr/bin/env python3
"""Preview one figure PDF page at its intended print width, including page margins."""

import argparse
import math
from pathlib import Path

DPI = 300


def describe_text(page, scale, pdf):
    # Exclude image data. Outlined lettering has no recoverable font size here.
    sizes = [
        span["size"] * scale
        for block in page.get_text("dict", flags=0)["blocks"]
        for line in block.get("lines", [])
        for span in line["spans"] if span["text"].strip()
    ]
    if sizes:
        print(f"Extractable text: {min(sizes):.2f}–{max(sizes):.2f} pt at print width")
    else:
        print("No extractable text. Font sizes unknown.")

    fonts = page.get_fonts()
    if not fonts:
        print("No page font resources.")
    for xref, ext, kind, name, resource, *_ in fonts:
        status = "embedding unknown"
        if xref and ext != "n/a":
            try:
                if page.parent.extract_font(xref)[3]:
                    status = "embedded"
            except (RuntimeError, ValueError, pdf.mupdf.FzErrorBase):
                pass  # The font could not be inspected. Leave its status unknown.
        elif xref and kind == "Type1" and name in pdf.Base14_fontnames:
            status = "not embedded"
        print(f"Font resource {resource} ({name or kind}): {status}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--width-mm", type=float, required=True, help="Printed width of the entire page")
    parser.add_argument("--out", type=Path, required=True, help="Directory for proof.png, gray.png and thumb.png")
    parser.add_argument("--page", type=int, default=1, help="Page number, starting at 1")
    args = parser.parse_args(argv)
    if not math.isfinite(args.width_mm) or args.width_mm <= 0:
        parser.error("--width-mm must be finite and positive")
    try:
        import pymupdf as pdf
    except ImportError:
        parser.error('Run python3 -m pip install "PyMuPDF>=1.24.3" to render proofs')

    try:
        with pdf.open(args.pdf) as doc:
            if not doc.is_pdf or doc.needs_pass:
                parser.error("Supply an unlocked PDF")
            if not 1 <= args.page <= len(doc):
                parser.error(f"--page must be between 1 and {len(doc)}")
            page = doc[args.page - 1]
            width, height = page.rect.width, page.rect.height
            if not (width > 0 and height > 0):
                parser.error("Invalid PDF page dimensions")
            pixels = args.width_mm * DPI / 25.4
            # Bound both rasters before allocating, including very tall thumbnails.
            for w in (pixels, 360):
                h = w * height / width
                if not (1 <= w <= 16000 and 1 <= h <= 16000 and w * h <= 24_000_000):
                    parser.error("Raster must fit 1–16000 pixels per side and 24 megapixels")

            describe_text(page, pixels / width * 72 / DPI, pdf)
            args.out.mkdir(parents=True, exist_ok=True)
            previews = [("proof", pixels, pdf.csRGB), ("gray", pixels, pdf.csGRAY),
                        ("thumb", 360, pdf.csRGB)]
            for name, w, color in previews:
                zoom = w / width
                image = page.get_pixmap(matrix=pdf.Matrix(zoom, zoom), colorspace=color)
                if name != "thumb":
                    image.set_dpi(DPI, DPI)
                path = args.out / f"{name}.png"
                image.save(str(path))
                print(path)
                del image
    except (OSError, RuntimeError, ValueError, pdf.mupdf.FzErrorBase) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
