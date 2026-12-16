#!/usr/bin/env python3
"""Verify every R19 short-table boundary resolves to one compiled PDF page."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {'Volume_I': 98, 'Volume_II': 96, 'Volume_III': 107, 'Complete_Master': 301}


def inspect(build, name, expected):
    tex_path = build / (name + '.tex')
    aux_path = build / (name + '.aux')
    tex = tex_path.read_text(encoding='utf-8')
    aux = aux_path.read_text(encoding='utf-8')
    declarations = re.findall(r'\\label\{too:shorttable-(\d+):(start|end)\}', tex)
    records = re.findall(r'\\newlabel\{too:shorttable-(\d+):(start|end)\}\{\{[^{}]*\}\{([^{}]*)\}', aux)
    pages = {}
    duplicates = []
    for number, end, page in records:
        key = (int(number), end)
        if key in pages:
            duplicates.append([*key, page])
        pages[key] = page
    wanted = {(number, end) for number in range(1, expected + 1) for end in ('start', 'end')}
    declared = [(int(number), end) for number, end in declarations]
    missing = sorted(wanted - set(pages))
    extra = sorted(set(pages) - wanted)
    split = [{'table': number, 'start_page': pages.get((number, 'start')), 'end_page': pages.get((number, 'end'))}
             for number in range(1, expected + 1)
             if pages.get((number, 'start')) != pages.get((number, 'end'))]
    boxed = tex.count(r'\begin{TOOshorttable}')
    correct_declarations = len(declared) == 2 * expected and set(declared) == wanted
    result = {
        'edition': name, 'expected_short_tables': expected, 'boxed_short_tables': boxed,
        'compiled_boundary_labels': len(pages), 'missing_labels': missing,
        'extra_labels': extra, 'duplicate_labels': duplicates, 'split_tables': split,
        'generated_declarations_complete_and_unique': correct_declarations,
        'long_tables_retained': tex.count(r'\begin{longtable}'),
        'pages': {str(number): pages.get((number, 'start')) for number in range(1, expected + 1)},
        'tex_sha256': hashlib.sha256(tex_path.read_bytes()).hexdigest(),
        'aux_sha256': hashlib.sha256(aux_path.read_bytes()).hexdigest(),
    }
    result['pass'] = boxed == expected and correct_declarations and not (missing or extra or duplicates or split)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--build-dir', default=os.environ.get('AMTO_BUILD_DIR', 'build'))
    parser.add_argument('--require-match', action='store_true')
    args = parser.parse_args()
    build = ROOT / args.build_dir
    results = [inspect(build, name, count) for name, count in EXPECTED.items()]
    report = {'revision': 19,
              'method': 'Compare actual generated table boundary labels and their compiled AUX page labels in all four editions',
              'source_tables_in_complete': 351, 'short_tables_in_complete': 301,
              'long_tables_in_complete': 50, 'editions': results,
              'pass': all(result['pass'] for result in results)}
    (build / 'SHORT_TABLE_CHECK_19.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    for result in results:
        status = 'PASS' if result['pass'] else 'FAIL'
        print(f'{result["edition"]}: {result["boxed_short_tables"]}/{result["expected_short_tables"]} short tables; '
              f'{len(result["split_tables"])} split; {len(result["missing_labels"])} missing boundaries; {status}')
    if args.require_match and not report['pass']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
