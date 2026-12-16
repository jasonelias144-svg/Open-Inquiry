#!/usr/bin/env python3
r"""Refresh the machine figure records from the reviewed Revision 19 TeX sources.

The locked master is read only. Its Appendix L supplies canonical titles and
key points; the actual plate sources supply openings, readings and scope notes.
Math is retained as TeX, with dollar delimiters converted to \( ... \).
The Figure 37 H spelling follows the requested figure correction and is logged
as differing from the unchanged Appendix L sentence.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json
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


def prose(text):
    text = re.sub(r'(?m)(?<!\\)%.*$', '', text)
    text = re.sub(r'\\vspace\*?\{[^}]*\}', ' ', text)
    text = re.sub(r'\\(?:noindent|par)\b', ' ', text)
    text = re.sub(r'(?<!\\)\$([^$]+)(?<!\\)\$',
                  lambda m: '\\(' + m.group(1) + '\\)', text)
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
    master_path = ROOT / 'source/A_Mathematical_Theory_of_Opposites_Master_19.txt'
    before = hashlib.sha256(master_path.read_bytes()).hexdigest()
    lines = master_path.read_text().splitlines()
    entries = {}
    for i, line in enumerate(lines):
        match = re.match(r'^Figure (\d+)\. (.*?)\. (?:Chapter|Appendix) .*, page \d+\.$', line)
        if match:
            entries[int(match.group(1))] = (match.group(2), lines[i + 1])
    assert len(entries) == 116
    records_path = ROOT / 'atlas/source_figures_15.json'
    snapshot = ROOT / 'atlas/source_figures_18_snapshot.json'
    if args.write and not snapshot.exists():
        snapshot.write_bytes(records_path.read_bytes())
    previous = json.loads((snapshot if snapshot.exists() else records_path).read_text())
    records = json.loads(records_path.read_text())
    previous_by_id = {r['number']: r for r in previous}
    segments = plate_segments()
    assert len(segments) == 116
    changes = []
    for rec in records:
        number = rec['number']
        title, body, source = segments[rec['stable_id']]
        expected_title, key_point = entries[number]
        assert title == expected_title, (number, title, expected_title)
        reading_mark = re.search(r'\\capline\{Reading the figure\}\s*\\par', body)
        scope_mark = re.search(r'\\scope\{', body)
        assert reading_mark and scope_mark and reading_mark.end() < scope_mark.start(), number
        scope, _ = braced(body, scope_mark.end() - 1)
        opening_stop = re.search(r'\\begin\{(?:center|tikzpicture|axis|minipage|tabular)\}', body)
        assert opening_stop, number
        opening = prose(body[:opening_stop.start()])
        reading = prose(body[reading_mark.end():scope_mark.start()])
        if number == 37:
            key_point = key_point.replace('\\mathcal H', 'H')
        updates = dict(title=expected_title, key_point=key_point,
                       opening=opening, reading=reading, scope=prose(scope),
                       source_file=source, source_verbatim=True)
        for key, value in updates.items():
            old = previous_by_id[number].get(key)
            if old != value:
                changes.append(dict(figure=number, field=key, old=old, new=value))
            rec[key] = value
    # The public atlas is independently versioned and its page locators come
    # from the actual Complete PDF. Refresh content without replacing pages.
    public_path = ROOT / 'atlas/Atlas_of_Figures_19.json'
    public = json.loads(public_path.read_text())
    public_records = public['figures']
    by_number = {rec['number']: rec for rec in records}
    assert len(public_records) == 116
    assert {rec['number'] for rec in public_records} == set(by_number)
    public_changes = []
    public_pages = {rec['number']: rec['page'] for rec in public_records}
    for rec in public_records:
        source = by_number[rec['number']]
        for key in ('stable_id', 'title', 'chapter', 'family', 'operations', 'key_point'):
            if rec.get(key) != source[key]:
                public_changes.append(dict(figure=rec['number'], field=key,
                                           old=rec.get(key), new=source[key]))
            rec[key] = source[key]
    public['version'] = '19'
    assert public_pages == {rec['number']: rec['page'] for rec in public_records}
    tsv_path = ROOT / 'atlas/Atlas_of_Figures_19.tsv'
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
        report = ROOT / 'reports/FIGURE_RECORD_REFRESH_19.json'
        report.write_text(json.dumps({
            'figures': 116, 'master_unchanged_sha256': before,
            'fields_refreshed_from_current_sources': ['title', 'key_point', 'opening', 'reading', 'scope'],
            'known_locked_master_disagreement': 'Figure37 AppendixL key point retains mathcal H; figure and machine record use H as required by read-log row69.',
            'changes': changes,
            'public_atlas_metadata_refreshed': True,
            'public_atlas_pages_preserved': True,
            'public_atlas_changes_this_run': public_changes,
        }, ensure_ascii=False, indent=2) + '\n')
        mapping_path = ROOT / 'atlas/figure_mapping_15.json'
        mapping = json.loads(mapping_path.read_text())
        by_stable = {str(r['stable_id']): r for r in records}
        for stable, item in mapping.get('new_family_assignments', {}).items():
            if stable in by_stable:
                item['title'] = by_stable[stable]['title']
        mapping_path.write_text(json.dumps(mapping, ensure_ascii=False, indent=2) + '\n')
    print(f'116 figure records parsed; {len(changes)} field updates compared with Revision18; master unchanged; ' + ('written' if args.write else 'dry run'))


if __name__ == '__main__':
    main()
