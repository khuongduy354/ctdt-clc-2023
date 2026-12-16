# CTĐT CLC · Công nghệ thông tin · Khóa 2023

Searchable copy of the 74-page HCMUS Information Technology CLC curriculum for the 2023 intake.

[Open the searchable reader](https://khuongduy354.github.io/ctdt-clc-2023/)

The static Vietnamese reader supports accent-insensitive full-text search, highlighted matches, links to individual pages, original scans, and downloadable text and searchable PDF. No external scripts, trackers, or services are required.

OCR uses Tesseract with Vietnamese and English language models at 300 DPI. The searchable PDF preserves the original scanned pages and adds an invisible OCR text layer. OCR can contain errors, especially in tables, handwriting, and course codes; verify important details against the scans.

Source: `CTDT_CLC_Khoa-2023-1.pdf`. This is an unofficial reading aid, not a revised or official curriculum.

## Rebuild

Install Python 3.12+, PyMuPDF, Tesseract, and its Vietnamese and English language packs. Place the original document at `docs/original.pdf`, then run:

```sh
python ocr.py
python build.py
```

Publish the `docs` directory with GitHub Pages. The original PDF, searchable PDF, plain text, and page scans are included.
