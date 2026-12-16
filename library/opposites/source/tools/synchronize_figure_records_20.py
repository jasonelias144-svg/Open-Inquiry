#!/usr/bin/env python3
r"""Refresh the machine figure records from the reviewed plate sources and selected Revision 20 master.

The locked master is read only. Its Appendix L supplies canonical titles and
key points; the actual plate sources supply openings, readings and scope notes.
Math is retained as TeX, with dollar delimiters converted to \( ... \).
Textual emphasis and letter macros become Markdown/Unicode; math remains TeX.
Stable source IDs join snapshots across printed-number changes.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import os
import re

ROOT = Path(__file__).resolve().parents[1]


def braced(text, start):
    assert text[start] == '{'
    depth = 1
    i = start + 1
    while i < len(text):
        if text[i] == '\\':
            i += 2
            continue
        if text[i] == '{':
            depth += 1
        elif text[i] == '}':
            depth -= 1
            if depth == 0:
                return text[start + 1:i], i + 1
        i += 1
    raise ValueError('Unclosed TeX argument')


def markdown_prose(text):
    r"""Translate balanced textual macros without consuming their contents.

    This is deliberately small: the figure prose uses \emph and \L{}.
    Math segments are excluded by prose(), so mathematical TeX is unchanged.
    """
    result = []
    start = 0
    for_emphasis = re.compile(r'\\emph\s*\{')
    while match := for_emphasis.search(text, start):
        result.append(text[start:match.start()].replace(r'\L{}', 'Ł'))
        contents, stop = braced(text, match.end() - 1)
        result.append('*' + markdown_prose(contents) + '*')
        start = stop
    result.append(text[start:].replace(r'\L{}', 'Ł'))
    return ''.join(result)


def prose(text):
    text = re.sub(r'(?m)(?<!\\)%.*$', '', text)
    text = re.sub(r'\\vspace\*?\{[^}]*\}', ' ', text)
    text = re.sub(r'\\(?:noindent|par)\b', ' ', text)
    text = re.sub(r'(?<!\\)\$([^$]+)(?<!\\)\$',
                  lambda m: '\\(' + m.group(1) + '\\)', text)
    pieces = re.split(r'(\\\(.*?\\\)|\\\[.*?\\\])', text, flags=re.S)
    text = ''.join(piece if piece.startswith((r'\(', r'\['))
                   else markdown_prose(piece) for piece in pieces)
    return re.sub(r'\s+', ' ', text).strip()


def plate_segments():
    out = {}
    files = [ROOT / 'figures/pilot_redraw_1-4.tex']
    files += sorted((ROOT / 'figures/groups').glob('TOO_monochrome_figures_*.tex'))
    pattern = re.compile(r'\\(?:figurehead|fhead)\{(\d+)\}\{([^}]+)\}\{')
    for path in files:
        text = path.read_text()
        matches = list(pattern.finditer(text))
        for index, match in enumerate(matches):
            title, end = braced(text, match.end() - 1)
            stop = matches[index + 1].start() if index + 1 < len(matches) else len(text)
            stable = int(match.group(1))
            assert stable not in out, stable
            out[stable] = (title, text[end:stop], path.name)
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    master_path = (ROOT / os.environ.get(
        'AMTO_MASTER', 'source/A_Mathematical_Theory_of_Opposites_Master_20.txt')).resolve()
    before = hashlib.sha256(master_path.read_bytes()).hexdigest()
    lines = master_path.read_text().splitlines()
    entries = {}
    for i, line in enumerate(lines):
        match = re.match(r'^Figure (\d+)\. (.*?)\. (?:Chapter|Appendix) (.*), page \d+\.$', line)
        if match:
            entries[int(match.group(1))] = (match.group(2), lines[i + 1], match.group(3))
    assert len(entries) == 116
    records_path = ROOT / 'atlas/source_figures_15.json'
    snapshot = ROOT / 'atlas/source_figures_19_snapshot.json'
    if args.write and not snapshot.exists():
        snapshot.write_bytes(records_path.read_bytes())
    previous = json.loads((snapshot if snapshot.exists() else records_path).read_text())
    records = json.loads(records_path.read_text())
    previous_by_id = {int(r['stable_id']): r for r in previous}
    assert len(previous_by_id) == 116
    assert len(records) == 116
    assert {int(r['stable_id']) for r in records} == set(previous_by_id)
    assert {int(r['number']) for r in records} == set(range(1, 117))
    segments = plate_segments()
    assert len(segments) == 116
    changes = []
    for rec in records:
        number = rec['number']
        title, body, source = segments[rec['stable_id']]
        expected_title, key_point, chapter = entries[number]
        assert title == expected_title, (number, title, expected_title)
        reading_mark = re.search(r'\\capline\{Reading the figure\}\s*\\par', body)
        scope_mark = re.search(r'\\scope\{', body)
        assert reading_mark and scope_mark and reading_mark.end() < scope_mark.start(), number
        scope, _ = braced(body, scope_mark.end() - 1)
        opening_stop = re.search(r'\\begin\{(?:center|tikzpicture|axis|minipage|tabular)\}', body)
        assert opening_stop, number
        opening = prose(body[:opening_stop.start()])
        reading = prose(body[reading_mark.end():scope_mark.start()])
        updates = dict(title=expected_title, chapter=chapter, key_point=prose(key_point),
                       opening=opening, reading=reading, scope=prose(scope),
                       source_file=source, source_verbatim=True)
        for key, value in updates.items():
            old = previous_by_id[int(rec['stable_id'])].get(key)
            if old != value:
                changes.append(dict(figure=number, stable_id=rec['stable_id'], field=key, old=old, new=value))
            rec[key] = value
    # The public atlas is independently versioned and its page locators come
    # from the actual Complete PDF. Refresh content without replacing pages.
    public_path = ROOT / 'atlas/Atlas_of_Figures_20.json'
    public = json.loads(public_path.read_text())
    public_records = public['figures']
    by_number = {rec['number']: rec for rec in records}
    assert len(public_records) == 116
    assert {rec['number'] for rec in public_records} == set(by_number)
    public_changes = []
    public_pages = {rec['number']: rec['page'] for rec in public_records}
    for rec in public_records:
        source = by_number[rec['number']]
        assert rec['stable_id'] == source['stable_id'], (rec['number'], rec['stable_id'], source['stable_id'])
        for key in ('stable_id', 'title', 'chapter', 'family', 'operations', 'key_point'):
            if rec.get(key) != source[key]:
                public_changes.append(dict(figure=rec['number'], field=key,
                                           old=rec.get(key), new=source[key]))
            rec[key] = source[key]
    public['version'] = '20'
    assert public_pages == {rec['number']: rec['page'] for rec in public_records}
    # The public atlas repeats the operation-to-figure index. Join it through
    # stable IDs as well, so a printed-number swap cannot leave a stale list.
    mapping_path = ROOT / 'atlas/figure_mapping_15.json'
    mapping = json.loads(mapping_path.read_text())
    number_by_stable = {int(rec['stable_id']): int(rec['number']) for rec in records}
    operation_by_id = {int(op['id']): op for op in mapping['operations']}
    assert len(operation_by_id) == len(mapping['operations'])
    assert {int(op['id']) for op in public['operations']} == set(operation_by_id)
    operation_changes = []
    for op in public['operations']:
        operation = operation_by_id[int(op['id'])]
        expected = sorted(number_by_stable[int(stable)] for stable in operation['stable_ids'])
        assert operation['figure_numbers'] == expected, (op['id'], operation['figure_numbers'], expected)
        attached = sorted(int(rec['number']) for rec in records
                          if str(op['id']) in [str(item) for item in rec['operations']])
        assert attached == expected, (op['id'], attached, expected)
        if op['figure_numbers'] != expected:
            operation_changes.append(dict(operation=op['id'], old=op['figure_numbers'], new=expected))
        op['figure_numbers'] = expected
    tsv_path = ROOT / 'atlas/Atlas_of_Figures_20.tsv'
    tsv_lines = tsv_path.read_text().splitlines()
    assert tsv_lines[0] == 'SPDX-License-Identifier: CC0-1.0'
    reader = csv.DictReader(tsv_lines[1:], delimiter='\t')
    fieldnames = reader.fieldnames
    tsv_records = list(reader)
    assert len(tsv_records) == 116
    assert {int(rec['number']) for rec in tsv_records} == set(by_number)
    public_by_number = {rec['number']: rec for rec in public_records}
    for row in tsv_records:
        source = public_by_number[int(row['number'])]
        for key in fieldnames:
            value = source[key]
            row[key] = ';'.join(map(str, value)) if isinstance(value, list) else str(value)
    assert hashlib.sha256(master_path.read_bytes()).hexdigest() == before
    if args.write:
        records_path.write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n')
        public_path.write_text(json.dumps(public, ensure_ascii=False, indent=2) + '\n')
        with tsv_path.open('w', newline='', encoding='utf-8') as handle:
            handle.write('SPDX-License-Identifier: CC0-1.0\n')
            writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter='\t')
            writer.writeheader()
            writer.writerows(tsv_records)
        report = ROOT / 'reports/FIGURE_RECORD_REFRESH_20.json'
        report.write_text(json.dumps({
            'figures': 116, 'master_unchanged_sha256': before,
            'fields_refreshed_from_current_sources': ['title', 'chapter', 'key_point', 'opening', 'reading', 'scope'],
            'selected_master': str(master_path.relative_to(ROOT)) if master_path.is_relative_to(ROOT) else str(master_path),
            'comparison_snapshot': str(snapshot.relative_to(ROOT)),
            'snapshot_join_key': 'stable_id',
            'changes': changes,
            'public_atlas_metadata_refreshed': True,
            'public_atlas_pages_preserved': True,
            'public_atlas_changes_this_run': public_changes,
            'public_operation_index_changes_this_run': operation_changes,
            'operation_indexes_verified_from_stable_ids': len(operation_by_id),
        }, ensure_ascii=False, indent=2) + '\n')
        by_stable = {str(r['stable_id']): r for r in records}
        for stable, item in mapping.get('new_family_assignments', {}).items():
            if stable in by_stable:
                item['title'] = by_stable[stable]['title']
        mapping_path.write_text(json.dumps(mapping, ensure_ascii=False, indent=2) + '\n')
    print(f'116 figure records parsed; {len(changes)} field updates compared with Revision19 by stable_id; master unchanged; ' + ('written' if args.write else 'dry run'))


if __name__ == '__main__':
    main()
