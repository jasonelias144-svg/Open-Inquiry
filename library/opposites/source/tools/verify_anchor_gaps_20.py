#!/usr/bin/env python3
"""Audit physical anchor-to-plate order by figure identity, with balanced AUX parsing.

All expected source anchors and plate headings must occur once. Anchor pages are
resolved from the PDF's actual named destinations, not inferred from printed
folios. Every plate must follow its own anchor. Longer delays are reported; no
unsupported upper-gap limit is imposed.
"""
from pathlib import Path
import argparse
import collections
import csv
import hashlib
import json
import os
import re
import fitz

ROOT = Path(__file__).resolve().parents[1]
EDITIONS = ('Volume_I', 'Volume_II', 'Volume_III', 'Complete_Master')


def balanced_group(text, start):
    if start >= len(text) or text[start] != '{':
        raise ValueError(('Expected a balanced AUX group', start))
    depth = 1
    position = start + 1
    while position < len(text):
        character = text[position]
        if character == '\\':
            position += 2  # An escaped brace is not a group delimiter.
            continue
        if character == '{':
            depth += 1
        elif character == '}':
            depth -= 1
            if depth == 0:
                return text[start + 1:position], position + 1
        position += 1
    raise ValueError(('Unclosed AUX group', start))


def aux_labels(aux):
    for match in re.finditer(r'\\newlabel\{fig:source-(\d+)\}', aux):
        contents, _ = balanced_group(aux, match.end())
        fields = []
        position = 0
        while position < len(contents):
            if contents[position].isspace():
                position += 1
                continue
            field, position = balanced_group(contents, position)
            fields.append(field)
        if len(fields) < 4:
            raise ValueError(('Incomplete hyperref AUX record', match.group(1), fields))
        yield int(match.group(1)), fields


def edition_figures(table, edition):
    if edition == 'Complete_Master':
        return set(table)
    if edition == 'Volume_I':
        return {number for number, row in table.items() if row['chapter_or_appendix'].isdigit() and int(row['chapter_or_appendix']) <= 49}
    if edition == 'Volume_II':
        return {number for number, row in table.items() if row['chapter_or_appendix'].isdigit() and 50 <= int(row['chapter_or_appendix']) <= 99}
    return {number for number, row in table.items() if not row['chapter_or_appendix'].isdigit() or int(row['chapter_or_appendix']) >= 100}


def inspect(build, edition, mapping, table):
    aux_path = build / (edition + '.aux')
    pdf_path = build / (edition + '.pdf')
    aux = aux_path.read_text(encoding='utf-8')
    expected = edition_figures(table, edition)
    anchors = {}
    anchor_duplicates = []
    unresolved = []
    unknown_stable_ids = []
    plates = collections.defaultdict(list)
    with fitz.open(pdf_path) as document:
        names = document.resolve_names()
        for stable, fields in aux_labels(aux):
            if stable not in mapping:
                unknown_stable_ids.append(stable)
                continue
            number = mapping[stable]
            if number in anchors:
                anchor_duplicates.append(number)
            destination = fields[3]
            target = names.get(destination)
            if target is None or target.get('page', -1) < 0:
                unresolved.append({'figure': number, 'stable_id': stable, 'destination': destination})
                page = None
            else:
                page = target['page'] + 1
            anchors[number] = {'stable_id': stable, 'source_section': fields[0],
                               'aux_page_label': fields[1], 'destination': destination,
                               'physical_page': page}
        for physical_page, page in enumerate(document, 1):
            matches = re.findall(r'\bFIGURE\s+(\d+)\s*/\s*(?:CHAPTER|APPENDIX)\b', page.get_text())
            for match in matches:
                plates[int(match)].append(physical_page)
        page_count = len(document)
    missing_anchors = sorted(expected - set(anchors))
    missing_plates = sorted(expected - set(plates))
    extra_anchors = sorted(set(anchors) - expected)
    extra_plates = sorted(set(plates) - expected)
    plate_duplicates = {str(number): pages for number, pages in plates.items() if len(pages) != 1}
    destination_counts = collections.Counter(anchor['destination'] for anchor in anchors.values())
    duplicate_destinations = {name: count for name, count in destination_counts.items() if count > 1}
    rows = []
    for number in sorted(expected):
        anchor = anchors.get(number, {})
        anchor_page = anchor.get('physical_page')
        plate_page = plates[number][0] if len(plates.get(number, [])) == 1 else None
        gap = None if anchor_page is None or plate_page is None else plate_page - anchor_page
        rows.append({'figure': number, **anchor, 'plate_physical_page': plate_page, 'gap_pages': gap})
    ordering_failures = [row for row in rows if row['gap_pages'] is not None and row['gap_pages'] <= 0]
    histogram = dict(sorted(collections.Counter(row['gap_pages'] for row in rows if row['gap_pages'] is not None).items()))
    errors = any((missing_anchors, missing_plates, extra_anchors, extra_plates, anchor_duplicates,
                  plate_duplicates, duplicate_destinations, unresolved, unknown_stable_ids, ordering_failures))
    return {'edition': edition, 'pdf_pages': page_count, 'expected_figures': len(expected),
            'anchor_count': len(anchors), 'plate_count': len(plates),
            'missing_anchors': missing_anchors, 'missing_plates': missing_plates,
            'extra_anchors': extra_anchors, 'extra_plates': extra_plates,
            'duplicate_anchors': anchor_duplicates, 'duplicate_plates': plate_duplicates,
            'duplicate_destinations': duplicate_destinations,
            'unresolved_destinations': unresolved, 'unknown_stable_ids': unknown_stable_ids,
            'ordering_failures': ordering_failures, 'gap_histogram': histogram,
            'delays_above_two_pages': [row for row in rows if row['gap_pages'] is not None and row['gap_pages'] > 2],
            'figures': rows, 'aux_sha256': hashlib.sha256(aux_path.read_bytes()).hexdigest(),
            'pdf_sha256': hashlib.sha256(pdf_path.read_bytes()).hexdigest(), 'pass': not errors}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--build-dir', default=os.environ.get('AMTO_BUILD_DIR', 'build'))
    parser.add_argument('--editions', choices=EDITIONS, nargs='+', default=list(EDITIONS))
    parser.add_argument('--require-match', action='store_true')
    args = parser.parse_args()
    build = ROOT / args.build_dir
    with (ROOT / 'figures/reading_order_concordance_08.csv').open(newline='', encoding='utf-8') as handle:
        concordance_rows = list(csv.DictReader(handle))
    if (len(concordance_rows) != 116
            or len({row['stable_source_id'] for row in concordance_rows}) != 116
            or len({row['reader_figure'] for row in concordance_rows}) != 116):
        raise ValueError('The raw concordance must have 116 rows with unique source and reader IDs')
    mapping = {int(row['stable_source_id']): int(row['reader_figure']) for row in concordance_rows}
    lines = (ROOT / 'FIGURE_SECTIONS_20.tsv').read_text(encoding='utf-8').splitlines()
    assignment_rows = list(csv.DictReader((line for line in lines if not line.startswith('#')), delimiter='\t'))
    if len(assignment_rows) != 116 or len({row['figure'] for row in assignment_rows}) != 116:
        raise ValueError('The raw section table must have 116 rows with unique figure IDs')
    table = {int(row['figure']): row for row in assignment_rows}
    if len(mapping) != 116 or set(table) != set(range(1, 117)) or set(mapping.values()) != set(table):
        raise ValueError('Expected all 116 figure identities in the assignment and concordance tables')
    results = [inspect(build, edition, mapping, table) for edition in args.editions]
    report = {'revision': 20,
              'method': 'Balanced AUX groups; stable-ID to reader-number concordance; actual PDF named destinations; identity-keyed plate headings',
              'acceptance': 'Every expected anchor and plate occurs once, every destination resolves, and each plate physical page is strictly after its own source anchor',
              'upper_gap_policy': 'Reported without an unsupported maximum; longtable deferral and earlier queued plates can add delay',
              'editions': results, 'pass': all(result['pass'] for result in results)}
    (build / 'ANCHOR_GAP_CHECK_20.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    for result in results:
        status = 'PASS' if result['pass'] else 'FAIL'
        print(f'{result["edition"]}: {result["anchor_count"]}/{result["expected_figures"]} anchors, '
              f'{result["plate_count"]}/{result["expected_figures"]} plates, '
              f'{len(result["ordering_failures"])} early plates; gaps {result["gap_histogram"]}; {status}')
    if args.require_match and not report['pass']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
