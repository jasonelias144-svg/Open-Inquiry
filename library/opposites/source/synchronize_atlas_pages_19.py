#!/usr/bin/env python3
"""Synchronize generated Revision 19 atlas locators; never modify either master."""
from pathlib import Path
import csv
import json
import os
import re
import fitz

ROOT = Path(__file__).resolve().parent
BUILD = (ROOT / os.environ.get('AMTO_BUILD_DIR', 'build')).resolve()
PLATE_RE = re.compile(r'FIGURE\s+(\d+)\s*[/•-]\s*(?:CHAPTER\s+\d+|APPENDIX\s+[A-M])', re.I)


def read_plate_pages(pdf_path):
    pages = {}
    duplicates = []
    with fitz.open(pdf_path) as document:
        page_count = len(document)
        for page_number, page in enumerate(document, 1):
            for match in PLATE_RE.finditer(page.get_text()):
                number = int(match.group(1))
                if number in pages:
                    duplicates.append(number)
                pages[number] = page_number
    if duplicates:
        raise ValueError(f'Duplicate printed figure numbers: {duplicates}')
    return page_count, pages


def synchronize():
    pdf = BUILD / 'Complete_Master.pdf'
    page_count, page_by_figure = read_plate_pages(pdf)
    expected = set(range(1, 117))
    if set(page_by_figure) != expected:
        raise ValueError(f'Complete figure inventory mismatch; missing={sorted(expected - set(page_by_figure))}, unexpected={sorted(set(page_by_figure) - expected)}')
    report = {'revision': 19, 'complete_pdf_pages': page_count,
              'figure_count': len(page_by_figure),
              'physical_pages': {str(n): page_by_figure[n] for n in range(1, 117)},
              'master_modified': False, 'pymupdf': fitz.VersionBind}
    # Validate all files before writing any updated locator artifact.
    json_updates = []
    for name in ('source_figures_15.json', 'Atlas_of_Figures_19.json'):
        path = ROOT / 'atlas' / name
        data = json.loads(path.read_text(encoding='utf-8'))
        figures = data if isinstance(data, list) else data['figures']
        if len(figures) != 116 or {item['number'] for item in figures} != expected:
            raise ValueError(f'Atlas figure inventory mismatch in {name}')
        for item in figures:
            item['page'] = page_by_figure[item['number']]
        if isinstance(data, dict):
            data['version'] = '19'
        json_updates.append((path, data))
    tsv_path = ROOT / 'atlas/Atlas_of_Figures_19.tsv'
    lines = tsv_path.read_text(encoding='utf-8').splitlines()
    if lines[0] != 'SPDX-License-Identifier: CC0-1.0':
        raise ValueError('Atlas TSV is missing its license header')
    reader = csv.DictReader(lines[1:], delimiter='\t')
    fieldnames = reader.fieldnames
    rows = list(reader)
    if len(rows) != 116 or {int(row['number']) for row in rows} != expected:
        raise ValueError('Atlas TSV figure inventory mismatch')
    for row in rows:
        row['page'] = str(page_by_figure[int(row['number'])])
    for path, data in json_updates:
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    with tsv_path.open('w', newline='', encoding='utf-8') as handle:
        handle.write('SPDX-License-Identifier: CC0-1.0\n')
        writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter='\t')
        writer.writeheader()
        writer.writerows(rows)
    (ROOT / 'reports').mkdir(exist_ok=True)
    (ROOT / 'reports/FIGURE_PAGE_LOCATORS_19.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(f'Updated all 116 figure page positions; complete PDF {page_count} pages; masters unchanged', flush=True)
    return report


if __name__ == '__main__':
    synchronize()
