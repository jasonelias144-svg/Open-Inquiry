#!/usr/bin/env python3
"""Compare all 116 rebuilt figure plates with the Revision 17 reference assets.

Requires PyMuPDF and Pillow. Example:
  python3 compare_figure_plates_18.py --baseline-assets OLD/assets \
      --current-assets NEW/assets --output FIGURE_COMPARISON_18.json

Figure identity is read from the printed heading, not assumed from page order.
The only accepted text edits are the three one-word changes specified in K3.
All other pages must have identical extracted text, dimensions, and RGB pixels.
"""
from pathlib import Path
import argparse
import difflib
import hashlib
import json
import re
import sys

import fitz
from PIL import Image, ImageChops

ASSETS = ('TOO_numbered_figures_public_08.pdf', 'TOO_pilot_figures_public_08.pdf')
EXPECTED = {
    2: ('No fixed words: every orbit', 'No fixed points: every orbit'),
    24: ('The same zero can mean different arrangements.', 'The same zero can mean different configurations.'),
    108: ('the fixed inputs of Inv are exactly', 'the fixed points of Inv are exactly'),
}
HEADING = re.compile(r'FIGURE\s+(\d+)\s*[/•-]\s*(?:CHAPTER\s+\d+|APPENDIX\s+[A-M])', re.I)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inventory(directory):
    documents = []
    figures = {}
    assets = []
    for filename in ASSETS:
        path = directory / filename
        document = fitz.open(path)
        documents.append(document)
        assets.append({'name': filename, 'bytes': path.stat().st_size, 'sha256': digest(path.read_bytes()), 'pages': len(document)})
        for index, page in enumerate(document):
            text = page.get_text()
            headings = list(HEADING.finditer(text))
            if len(headings) != 1:
                raise ValueError(f'{filename}, page {index + 1}: expected one plate heading, found {len(headings)}')
            number = int(headings[0][1])
            if number in figures:
                raise ValueError(f'Duplicate figure {number}')
            figures[number] = {'filename': filename, 'index': index, 'page': page, 'text': text}
    if set(figures) != set(range(1, 117)):
        raise ValueError(f'Expected figures 1–116; found {sorted(figures)}')
    return documents, figures, assets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline-assets', type=Path, required=True)
    parser.add_argument('--current-assets', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--dpi', type=int, default=96)
    parser.add_argument('--render-dir', type=Path, help='Optional 150 dpi before/after renders of the three expected changed plates')
    args = parser.parse_args()
    if args.dpi < 72:
        parser.error('--dpi must be at least 72')
    olddocs, old, oldassets = inventory(args.baseline_assets)
    newdocs, new, newassets = inventory(args.current_assets)
    rows = []
    failures = []
    text_changes = []
    raster_changes = []
    for number in range(1, 117):
        left, right = old[number], new[number]
        oldpage, newpage = left['page'], right['page']
        same_size = tuple(oldpage.rect) == tuple(newpage.rect)
        oldpix = oldpage.get_pixmap(dpi=args.dpi, colorspace=fitz.csRGB, alpha=False)
        newpix = newpage.get_pixmap(dpi=args.dpi, colorspace=fitz.csRGB, alpha=False)
        same_raster = oldpix.width == newpix.width and oldpix.height == newpix.height and oldpix.samples == newpix.samples
        same_text = left['text'] == right['text']
        if not same_text:
            text_changes.append(number)
        if not same_raster:
            raster_changes.append(number)
        expected = EXPECTED.get(number)
        expected_text = left['text']
        if expected:
            if expected_text.count(expected[0]) != 1:
                failures.append({'figure': number, 'issue': 'expected old phrase is absent or not unique'})
            expected_text = expected_text.replace(*expected, 1)
        exactly_expected_text = right['text'] == expected_text
        if not exactly_expected_text:
            failures.append({'figure': number, 'issue': 'extracted text differs beyond the intended one-word change'})
        if not same_size:
            failures.append({'figure': number, 'issue': 'page dimensions changed'})
        if not expected and not same_raster:
            failures.append({'figure': number, 'issue': 'unmodified plate pixels changed'})
        if expected and same_raster:
            failures.append({'figure': number, 'issue': 'expected text replacement has no visible pixel change'})
        box = None
        if not same_raster and oldpix.width == newpix.width and oldpix.height == newpix.height:
            before = Image.frombytes('RGB', (oldpix.width, oldpix.height), oldpix.samples)
            after = Image.frombytes('RGB', (newpix.width, newpix.height), newpix.samples)
            box = ImageChops.difference(before, after).getbbox()
        row = {
            'figure': number,
            'asset': right['filename'],
            'baseline_asset_page': left['index'] + 1,
            'current_asset_page': right['index'] + 1,
            'same_page_dimensions': same_size,
            'same_extracted_text': same_text,
            'text_change_exactly_as_requested': exactly_expected_text,
            'same_rgb_raster': same_raster,
            'baseline_text_sha256': digest(left['text'].encode()),
            'current_text_sha256': digest(right['text'].encode()),
            'baseline_raster_sha256': digest(oldpix.samples),
            'current_raster_sha256': digest(newpix.samples),
            'changed_pixel_bbox_at_comparison_dpi': box,
        }
        if expected:
            row['expected_replacement'] = {'old': expected[0], 'new': expected[1]}
            row['text_diff'] = list(difflib.unified_diff(left['text'].splitlines(), right['text'].splitlines(), lineterm=''))
            if args.render_dir:
                args.render_dir.mkdir(parents=True, exist_ok=True)
                for label, page in [('before', oldpage), ('after', newpage)]:
                    page.get_pixmap(dpi=150, colorspace=fitz.csRGB, alpha=False).save(args.render_dir / f'figure_{number}_{label}.png')
        rows.append(row)
    report = {
        'status': 'PASS' if not failures else 'FAIL',
        'method': 'Printed-heading identity, complete PyMuPDF text comparison, exact RGB raster byte comparison; no perceptual tolerance.',
        'pymupdf_version': fitz.VersionBind,
        'comparison_dpi': args.dpi,
        'figure_count': len(rows),
        'expected_changed_figures': sorted(EXPECTED),
        'observed_text_changed_figures': text_changes,
        'observed_raster_changed_figures': raster_changes,
        'unchanged_text_and_raster_count': sum(r['same_extracted_text'] and r['same_rgb_raster'] for r in rows),
        'baseline_assets': oldassets,
        'current_assets': newassets,
        'failures': failures,
        'figures': rows,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    for document in olddocs + newdocs:
        document.close()
    print(f"{report['status']}: {len(rows)} figures; text changes {text_changes}; raster changes {raster_changes}; {report['unchanged_text_and_raster_count']} unchanged in full text and exact RGB pixels at {args.dpi} dpi")
    for failure in failures:
        print(failure)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
