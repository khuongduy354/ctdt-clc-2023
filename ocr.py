"""Create searchable text and a PDF overlay without changing source scans."""
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import os
import subprocess
import fitz

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'docs/original.pdf'
TMP = ROOT / 'tmp/pdfs'

def process(index):
    base = TMP / f'page-{index + 1:02}'
    with fitz.open(SOURCE) as doc:
        page = doc[index]
        if not base.with_suffix('.pdf').exists():
            page.get_pixmap(dpi=300).save(str(base) + '.png')
            subprocess.run(['tesseract', str(base) + '.png', str(base), '-l', 'vie+eng',
                            '--dpi', '300', '-c', 'textonly_pdf=1', 'pdf', 'txt', 'tsv'],
                           env={**os.environ, 'OMP_THREAD_LIMIT': '1'}, check=True,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            base.with_suffix('.png').unlink()
        page.get_pixmap(matrix=fitz.Matrix(1.8, 1.8)).save(str(ROOT / f'docs/pages/{index + 1:02}.jpg'))
    return index

if __name__ == '__main__':
    (ROOT / 'docs/pages').mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(max_workers=4) as pool:
        for result in as_completed([pool.submit(process, i) for i in range(74)]):
            print(f'OCR page {result.result() + 1}/74', flush=True)
    with fitz.open(SOURCE) as doc:
        texts = []
        for i, page in enumerate(doc):
            base = TMP / f'page-{i + 1:02}'
            with fitz.open(base.with_suffix('.pdf')) as overlay:
                page.show_pdf_page(page.rect, overlay, 0)
            texts.append(base.with_suffix('.txt').read_text())
        doc.set_metadata({**doc.metadata, 'title': 'CTDT CLC - Cong nghe thong tin - Khoa 2023',
                          'subject': 'Vietnamese and English searchable OCR'})
        doc.save(ROOT / 'docs/ctdt-clc-2023-searchable.pdf', garbage=4, deflate=True)
    (ROOT / 'docs/ctdt-clc-2023.txt').write_text('\n\n'.join(f'--- Trang {i + 1} / 74 ---\n\n{t}' for i,t in enumerate(texts)))
    print('Searchable PDF and text complete.', flush=True)
