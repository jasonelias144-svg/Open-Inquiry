#!/usr/bin/env python3
"""Locate selected review phrases and render their pages with Poppler.

Usage: render_review_pages.py PDF ANCHORS_JSON OUTPUT_DIRECTORY
Outputs images and a hash-bound manifest. Rendering does not itself constitute
visual inspection; each page begins with status rendered_pending_visual_review.
"""
import concurrent.futures
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import unicodedata

import fitz


def normalize(text):
    text = unicodedata.normalize('NFKC', text)
    text = re.sub(r'(?<=\w)-\s*\n\s*(?=\w)', '', text)
    return ' '.join(text.split())


def main():
    pdf, anchor_file, out_dir = map(Path, sys.argv[1:4])
    out_dir.mkdir(parents=True, exist_ok=True)
    pdf_hash = hashlib.sha256(pdf.read_bytes()).hexdigest()
    poppler = shutil.which('pdftoppm')
    if not poppler:
        raise SystemExit('pdftoppm unavailable; no image review can be claimed.')
    anchors = json.loads(anchor_file.read_text())
    with fitz.open(pdf) as doc:
        texts = [normalize(p.get_text()) for p in doc]
        boxes = [list(p.rect) for p in doc]
    targets = []
    page_targets = {}
    for row in anchors:
        identifier, section, phrase = row[:3]
        options = row[3] if len(row) > 3 else {}
        minimum = options.get('minimum_page', 1)
        query = normalize(phrase).lower()
        matches = [
            i + 1 for i, text in enumerate(texts)
            if i + 1 >= minimum and query in text.lower()
        ]
        targets.append({'id': identifier, 'section': section, 'phrase': phrase,
                        'matched_pdf_pages_1_based': matches})
        for page in matches:
            page_targets.setdefault(page, []).append(identifier)
    missing = [t['id'] for t in targets if not t['matched_pdf_pages_1_based']]
    if missing:
        raise SystemExit('Unlocated anchors: ' + ', '.join(missing))

    def render(page):
        prefix = out_dir / f'page_{page:04d}'
        command = [poppler, '-f', str(page), '-l', str(page), '-singlefile',
                   '-r', '144', '-png', str(pdf), str(prefix)]
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        image = prefix.with_suffix('.png')
        return {
            'pdf_page_number_1_based': page,
            'pdf_page_index_0_based': page - 1,
            'page_rect_points': boxes[page - 1],
            'target_ids': page_targets[page],
            'image_path': str(image),
            'image_sha256': hashlib.sha256(image.read_bytes()).hexdigest(),
            'render_command': command,
            'render_stderr': result.stderr,
            'inspection_status': 'rendered_pending_visual_review',
        }

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        rendered = list(pool.map(render, sorted(page_targets)))
    unchanged = hashlib.sha256(pdf.read_bytes()).hexdigest() == pdf_hash
    manifest = {
        'pdf_path': str(pdf), 'pdf_sha256': pdf_hash, 'pdf_page_count': len(texts),
        'pdf_unchanged_during_render': unchanged,
        'anchor_file': str(anchor_file),
        'anchor_file_sha256': hashlib.sha256(anchor_file.read_bytes()).hexdigest(),
        'rasterizer': poppler, 'dpi': 144,
        'scope': 'Selected changed math/citation passages only; pending manual image inspection.',
        'targets': targets, 'pages': rendered,
    }
    (out_dir / 'render_manifest.json').write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + '\n'
    )
    print(json.dumps({'pdf_sha256': pdf_hash, 'page_count': len(texts),
                      'target_count': len(targets), 'rendered_pages': len(rendered),
                      'pages': sorted(page_targets),
                      'unchanged': unchanged}, indent=2))
    if not unchanged:
        raise SystemExit('PDF changed during render; evidence must be regenerated.')


if __name__ == '__main__':
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    main()
