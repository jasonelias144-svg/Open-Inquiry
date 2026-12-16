#!/usr/bin/env python3
"""Compare actual generated/compiled figure anchors with FIGURE_SECTIONS_20.tsv.

The supplied platesections.py is retained unchanged: it recomputes the obsolete
word-matching heuristic and therefore cannot validate Revision 20's placements.
This check reads actual TeX marker/label order and the compiled AUX section labels.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import os
import re

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--build-dir', default=os.environ.get('AMTO_BUILD_DIR', 'build'))
    parser.add_argument('--tex-only', action='store_true', help='generation check only; do not claim compiled placement')
    parser.add_argument('--require-match', action='store_true')
    arguments = parser.parse_args()
    build = ROOT / arguments.build_dir
    table = ROOT / 'FIGURE_SECTIONS_20.tsv'
    lines = table.read_text(encoding='utf-8').splitlines()
    rows = list(csv.DictReader((line for line in lines if not line.startswith('#')), delimiter='\t'))
    expected = {int(row['figure']): row['chapter_or_appendix'] + '.' + row['section'] for row in rows}
    with (ROOT / 'figures/reading_order_concordance_08.csv').open(newline='', encoding='utf-8') as handle:
        mapping = {int(row['stable_source_id']): int(row['reader_figure']) for row in csv.DictReader(handle)}
    wanted = set(range(1, 117))
    if set(expected) != wanted or len(rows) != 116 or set(mapping.values()) != wanted:
        raise ValueError('Expected a one-to-one inventory of 116 source/printed figures')
    tex_path = build / 'Complete_Master.tex'
    text = tex_path.read_text(encoding='utf-8')
    current = None
    tex_sections = {}
    for match in re.finditer(r'\\TOOsectionmarker\{([A-M0-9]+\.\d+)\}|\\label\{fig:source-(\d+)\}', text):
        if match.group(1):
            current = match.group(1)
        else:
            number = mapping[int(match.group(2))]
            if number in tex_sections:
                raise ValueError(f'Duplicate figure anchor in generated TeX: {number}')
            tex_sections[number] = current
    aux_sections = {}
    aux_path = build / 'Complete_Master.aux'
    if not arguments.tex_only:
        aux = aux_path.read_text(encoding='utf-8')
        for match in re.finditer(r'\\newlabel\{fig:source-(\d+)\}\{\{([^{}]*)\}\{([^{}]*)\}', aux):
            number = mapping[int(match.group(1))]
            if number in aux_sections:
                raise ValueError(f'Duplicate figure anchor in compiled AUX: {number}')
            aux_sections[number] = match.group(2)
    differences = []
    for number in range(1, 117):
        if tex_sections.get(number) != expected[number] or (not arguments.tex_only and aux_sections.get(number) != expected[number]):
            differences.append({'figure': number, 'expected_section': expected[number], 'tex_section': tex_sections.get(number), 'aux_section': aux_sections.get(number)})
    extra = sorted((set(tex_sections) | set(aux_sections)) - wanted)
    report = {
        'revision': 20,
        'method': 'actual generated TeX section-marker/figure-label order and compiled AUX current-section labels',
        'tex_only': arguments.tex_only,
        'expected_count': 116,
        'tex_anchor_count': len(tex_sections),
        'aux_anchor_count': len(aux_sections),
        'table_sha256': hashlib.sha256(table.read_bytes()).hexdigest(),
        'tex_sha256': hashlib.sha256(tex_path.read_bytes()).hexdigest(),
        'aux_sha256': None if arguments.tex_only else hashlib.sha256(aux_path.read_bytes()).hexdigest(),
        'expected': expected, 'tex_sections': tex_sections, 'aux_sections': aux_sections,
        'differences': differences, 'extra_figures': extra,
        'pass': not differences and not extra and len(tex_sections) == 116 and (arguments.tex_only or len(aux_sections) == 116),
    }
    output = build / ('FIGURE_SECTION_CHECK_20_TEX_ONLY.json' if arguments.tex_only else 'FIGURE_SECTION_CHECK_20.json')
    output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    mode = 'generated TeX only' if arguments.tex_only else 'generated TeX and compiled AUX'
    print(f'Figure sections ({mode}): {len(tex_sections)} anchors; {len(differences)} mismatches against all 116 explicit targets')
    if arguments.require_match and not report['pass']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
