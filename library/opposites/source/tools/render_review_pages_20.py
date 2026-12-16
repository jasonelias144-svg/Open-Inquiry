#!/usr/bin/env python3
"""Retain selected final pages and contact sheets for explicit human visual review.

This script records rendering evidence, not an automatic visual acceptance.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import fitz
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'reports/final_visuals_20')
    args = parser.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    complete = ROOT / 'pdf/AMTO_Revision_20_Complete.pdf'
    with fitz.open(complete) as doc:
        total = len(doc)
    selections = {'front_and_boundaries': [1, 2, 3, 11, 12, 13, 44, 45, total-1, total],
                  'widow_orphan': [187, 188, 444, 445],
                  'leadins': [495, 496, 1036, 1037, 1068, 1069, 1079, 1080]}
    table_report = ROOT / 'reports/final_checks_20/splittables.tsv'
    if table_report.is_file():
        selections['table_continuations'] = sorted({int(n) for line in table_report.read_text().splitlines()[1:]
                    for n in line.split('\t')[0].split('-')})
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
    records = []
    proof = fitz.open()
    seen = set()

    def group(label, items):
        for batch in range(0, len(items), 6):
            cells = []
            for path, page_number in items[batch:batch+6]:
                with fitz.open(path) as d:
                    pg = d[page_number-1]
                    pix = pg.get_pixmap(matrix=fitz.Matrix(1, 1), alpha=False, colorspace=fitz.csRGB)
                    im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
                    im.thumbnail((600, 777), Image.Resampling.LANCZOS)
                    cell = Image.new('RGB', (620, 815), 'white')
                    cell.paste(im, ((620-im.width)//2, 30))
                    draw = ImageDraw.Draw(cell)
                    short = path.stem.replace('AMTO_Revision_20_', '')
                    draw.text((10, 5), f'{short} — PDF page {page_number}', font=font, fill='black')
                    cells.append(cell)
                    if (str(path), page_number) not in seen:
                        proof.insert_pdf(d, from_page=page_number-1, to_page=page_number-1)
                        seen.add((str(path), page_number))
                    records.append({'group': label, 'file': str(path.relative_to(ROOT)),
                                    'pdf_sha256': sha(path), 'physical_page': page_number,
                                    'printed_label': pg.get_label()})
            sheet = Image.new('RGB', (1240, 815*((len(cells)+1)//2)), '#d4d4d4')
            for i, cell in enumerate(cells):
                sheet.paste(cell, ((i%2)*620, (i//2)*815))
            sheet.save(out / f'{label}_{batch//6+1:02d}.png', optimize=True)

    for label, pages in selections.items():
        group(label, [(complete, n) for n in pages])
    group('volume_samples', [(ROOT/f'pdf/AMTO_Revision_20_{name}.pdf', n)
          for name in ('Volume_I', 'Volume_II', 'Volume_III') for n in (1, 2, 11, 12)])
    group('covers', [(ROOT/f'pdf/AMTO_Revision_20_{name}_Front_Cover.pdf', 1)
          for name in ('Complete', 'Volume_I', 'Volume_II', 'Volume_III')])
    proof.save(out/'Review_Pages_20.pdf', garbage=4, deflate=True)
    proof.close()
    report = {'revision': 20, 'purpose': 'Rendered evidence; requires direct visual inspection',
              'unique_pages': len(seen), 'records': records}
    (out/'Review_Pages_20.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({'unique_pages': len(seen), 'sheets': len(list(out.glob('*.png')))}, indent=2))


if __name__ == '__main__':
    main()
