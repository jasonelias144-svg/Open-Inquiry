#!/usr/bin/env python3
"""Match every final figure and anchor to the supplied Revision 18 reference."""
from pathlib import Path
import argparse
import collections
import csv
import hashlib
import json
import re
import fitz

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--require-match', action='store_true')
    args = parser.parse_args()
    atlas = json.loads((ROOT / 'atlas/Atlas_of_Figures_18.json').read_text())
    mapping = {int(row['stable_id']): int(row['number']) for row in atlas['figures']}
    aux = (ROOT / 'build/Complete_Master.aux').read_text()
    destinations = {}
    for match in re.finditer(r'\\newlabel\{fig:source-(\d+)\}\{\{[^}]*\}\{\d+\}\{[^}]*\}\{([^}]*)\}', aux):
        destinations[mapping[int(match.group(1))]] = match.group(2)
    pdf = ROOT / 'build/Complete_Master.pdf'
    with fitz.open(pdf) as document:
        names = document.resolve_names()
        anchors = {number: names[name]['page'] + 1 for number, name in destinations.items()}
        plates = {}
        for page_number, page in enumerate(document, 1):
            for match in re.finditer(r'FIGURE\s+(\d+)\s*/\s*(?:CHAPTER|APPENDIX)', page.get_text()):
                number = int(match.group(1))
                if number in plates:
                    raise ValueError(f'Duplicate figure {number}')
                plates[number] = page_number
        page_count = len(document)
    expected_numbers = set(range(1, 117))
    if set(anchors) != expected_numbers or set(plates) != expected_numbers:
        raise ValueError('Final PDF does not contain exactly 116 anchors and 116 plates')
    reference_lines = (ROOT / 'PLATE_PAGES_18_TL2023.tsv').read_text().splitlines()
    reference = {int(row['figure']): {key: int(row[key]) for key in ('anchor_page', 'plate_page', 'gap')}
                 for row in csv.DictReader((line for line in reference_lines if not line.startswith('#')), delimiter='\t')}
    actual = {number: {'anchor_page': anchors[number], 'plate_page': plates[number],
                       'gap': plates[number] - anchors[number]} for number in range(1, 117)}
    differences = [{'figure': number, 'reference': reference[number], 'actual': actual[number]}
                   for number in range(1, 117) if actual[number] != reference[number]]
    counts = collections.Counter(row['gap'] for row in actual.values())
    report = {'revision': 18, 'physical_pages': page_count,
              'pdf_sha256': hashlib.sha256(pdf.read_bytes()).hexdigest(),
              'anchor_count': len(anchors), 'plate_count': len(plates),
              'gap_distribution': dict(sorted(counts.items())),
              'plate_page_differences': sum(row['actual']['plate_page'] != row['reference']['plate_page'] for row in differences),
              'anchor_page_differences': sum(row['actual']['anchor_page'] != row['reference']['anchor_page'] for row in differences),
              'differences': differences, 'actual': actual, 'pass': not differences}
    (ROOT / 'reports/REFERENCE_PLACEMENT_CHECK_18.json').write_text(json.dumps(report, indent=2) + '\n')
    print(f'Reference placement: {len(anchors)} anchors, {len(plates)} plates; '
          f'{report["anchor_page_differences"]} anchor-page differences, '
          f'{report["plate_page_differences"]} plate-page differences; gaps {dict(sorted(counts.items()))}')
    if args.require_match and differences:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
