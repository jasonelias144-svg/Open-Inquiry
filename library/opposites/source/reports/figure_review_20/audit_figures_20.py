#!/usr/bin/env python3
"""Independent Revision 20 plate identity, cross-reference and PDF-order checks.

Does not import the production synchronization, relabeling or page-locator code.
The only output mutation is the requested JSON report.
"""
from pathlib import Path
import argparse
import bisect
import collections
import csv
import hashlib
import json
import re
import unicodedata

import fitz


def plain(value):
    return ' '.join(unicodedata.normalize('NFKC', value).split())


def live_tex(value):
    return re.sub(r'(?m)(?<!\\)%.*$', '', value)


def plates(path):
    text = live_tex(path.read_text(encoding='utf-8'))
    matches = list(re.finditer(r'\\(?:figurehead|fhead)\{(\d+)\}\{([^}]*)\}\{([^}]*)\}', text))
    return [{'number': int(match[1]), 'chapter': match[2], 'title': match[3],
             'body': text[match.end():matches[index + 1].start() if index + 1 < len(matches) else len(text)]}
            for index, match in enumerate(matches)]


def mentions(text):
    return [int(n) for n in re.findall(r'\bFIGURE\s+0?(\d{1,3})\b', text, flags=re.I)]


def pdf_plate(page):
    text = page.get_text()
    match = re.search(r'\bFIGURE\s+(\d+)\s*/\s*(?:CHAPTER|APPENDIX)\s+([^\n]+)', text)
    if not match:
        return None
    number = int(match[1])
    blocks = [block for block in page.get_text('dict')['blocks'] if 'lines' in block]
    title = None
    for block in blocks:
        spans = [span for line in block['lines'] for span in line['spans']]
        if spans and 'LMSans' in spans[0]['font'] and 'Bold' in spans[0]['font']:
            title = plain(' '.join(span['text'] for span in spans))
            break
    assert title, ('No plate title block', number)
    return {'number': number, 'chapter': plain(match[2]), 'title': title, 'text': text,
            'references': mentions(text[:match.start()] + text[match.end():])}


def aux_fields(tail):
    """Read immediate children of an AUX record's outer brace group."""
    fields = []
    depth = 0
    start = None
    escaped = False
    for position, character in enumerate(tail):
        if escaped:
            escaped = False
            continue
        if character == '\\':
            escaped = True
            continue
        if character == '{':
            depth += 1
            if depth == 2:
                start = position + 1
        elif character == '}':
            if depth == 2:
                fields.append(tail[start:position])
            depth -= 1
            if depth == 0:
                break
    assert depth == 0 and len(fields) >= 4, tail
    return fields


def check_anchors(root, build, document, public_number, measured):
    with (root / 'FIGURE_SECTIONS_20.tsv').open(encoding='utf-8') as handle:
        rows = list(csv.DictReader((line for line in handle if not line.startswith('#')), delimiter='\t'))
    expected = {int(row['figure']): row['chapter_or_appendix'] + '.' + row['section'] for row in rows}
    assert set(expected) == set(measured)
    tex_path = build / 'Complete_Master.tex'
    aux_path = build / 'Complete_Master.aux'
    tex = tex_path.read_text(encoding='utf-8')
    markers = [(match.start(), match[1]) for match in re.finditer(r'\\TOOsectionmarker\{([^}]+)\}', tex)
               if re.fullmatch(r'[A-M0-9]+\.\d+', match[1])]
    positions = [position for position, section in markers]
    tex_sections = {}
    for match in re.finditer(r'\\label\{fig:source-(\d+)\}', tex):
        number = public_number[int(match[1])]
        assert number not in tex_sections, number
        previous = bisect.bisect_right(positions, match.start()) - 1
        assert previous >= 0, number
        tex_sections[number] = markers[previous][1]
    assert tex_sections == expected
    labels = {}
    for line in aux_path.read_text(encoding='utf-8').splitlines():
        match = re.match(r'\\newlabel\{fig:source-(\d+)\}', line)
        if match:
            stable = int(match[1])
            assert stable not in labels, stable
            labels[stable] = aux_fields(line[match.end():])
    assert set(labels) == set(public_number)
    names = document.resolve_names()
    anchors = []
    for stable, fields in labels.items():
        number = public_number[stable]
        assert fields[0] == expected[number], (number, fields[0], expected[number])
        target = names.get(fields[3])
        assert target and target.get('page', -1) >= 0, (number, fields[3])
        page = target['page'] + 1
        assert page < measured[number], (number, page, measured[number])
        anchors.append({'number': number, 'stable_id': stable, 'section': fields[0],
                        'destination': fields[3], 'anchor_physical_page': page,
                        'plate_physical_page': measured[number], 'gap_pages': measured[number] - page})
    assert len({row['destination'] for row in anchors}) == 116
    return {'count': 116, 'all_sections_match_explicit_table': True,
            'all_plates_follow_their_own_anchors': True,
            'tex_sha256': hashlib.sha256(tex_path.read_bytes()).hexdigest(),
            'aux_sha256': hashlib.sha256(aux_path.read_bytes()).hexdigest(),
            'figures': sorted(anchors, key=lambda row: row['number'])}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--package', type=Path, required=True)
    parser.add_argument('--master', type=Path)
    parser.add_argument('--complete', type=Path)
    parser.add_argument('--build-dir', type=Path,
                        help='Read the final Complete AUX and TeX for independent anchor verification.')
    parser.add_argument('--require-locators', action='store_true',
                        help='Require all selected-master page locators to equal the Complete PDF.')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    assert not args.require_locators or args.complete, '--require-locators needs --complete'
    assert not args.build_dir or args.complete, '--build-dir needs --complete'
    root = args.package.resolve()
    master = args.master or root / 'source/A_Mathematical_Theory_of_Opposites_Master_20.txt'
    master_text = master.read_text(encoding='utf-8')
    appendix = master_text.split('\nAPPENDIX L\n', 1)[1].split('\nAPPENDIX M\n', 1)[0]
    entries = {int(match[1]): {'title': match[2], 'chapter': match[3], 'locator': int(match[4])}
               for match in re.finditer(r'^Figure (\d+)\. (.*?)\. (?:Chapter|Appendix) (.*), page (\d+)\.$', appendix, flags=re.M)}
    assert set(entries) == set(range(1, 117))
    with (root / 'figures/reading_order_concordance_08.csv').open(newline='', encoding='utf-8') as handle:
        concordance = list(csv.DictReader(handle))
    public_number = {int(row['stable_source_id']): int(row['reader_figure']) for row in concordance}
    assert len(public_number) == 116
    assert set(public_number.values()) == set(entries)
    source_paths = [root / 'figures/pilot_redraw_1-4.tex',
                    *sorted((root / 'figures/groups').glob('TOO_monochrome_figures_*.tex'))]
    source = {}
    generated = {}
    for path in source_paths:
        print_path = root / 'figures/groups_print' / (path.name if path.name != 'pilot_redraw_1-4.tex' else 'pilot_redraw_public_08.tex')
        original_plates = plates(path)
        printed_plates = plates(print_path)
        assert len(original_plates) == len(printed_plates) == 4, path.name
        for old, new in zip(original_plates, printed_plates):
            stable = old['number']
            number = public_number[stable]
            assert stable not in source, stable
            source[stable] = old
            assert number not in generated, number
            generated[number] = new
            assert new['number'] == number, (stable, number, new['number'])
            assert new['title'] == old['title'] == entries[number]['title'], number
            assert new['chapter'] == entries[number]['chapter'], (number, new['chapter'], entries[number]['chapter'])
            expected_refs = [public_number[n] for n in mentions(old['body']) if n in public_number]
            assert mentions(new['body']) == expected_refs, ('Cross-reference identity mismatch', number)
            for reference in re.findall(r'\\xref\{([^}]*)\}', new['body']):
                hit = re.fullmatch(r'FIGURE (\d+): (.*)', reference)
                if hit:
                    assert hit[2] == entries[int(hit[1])]['title'].upper(), ('Cross-reference title', number, reference)
    assert len(source) == len(generated) == 116
    asset_rows = []
    for filename, first_stable, count in [('TOO_pilot_figures_public_08.pdf', 1, 4),
                                          ('TOO_numbered_figures_public_08.pdf', 13, 112)]:
        with fitz.open(root / 'assets' / filename) as document:
            assert len(document) == count
            for index, page in enumerate(document):
                stable = first_stable + index
                number = public_number[stable]
                record = pdf_plate(page)
                assert record and record['number'] == number, (filename, index, number)
                assert record['title'] == entries[number]['title'], ('Asset title', number, record['title'], entries[number]['title'])
                assert record['chapter'] == entries[number]['chapter'], ('Asset chapter', number)
                expected_refs = mentions(generated[number]['body'])
                assert collections.Counter(record['references']) == collections.Counter(expected_refs), ('Asset references', number, record['references'], expected_refs)
                extracted = plain(record['text']).upper()
                for reference in re.findall(r'\\xref\{(FIGURE [^}]*)\}', generated[number]['body']):
                    assert plain(reference) in extracted, ('Rendered cross-reference title', number, reference)
                asset_rows.append({'number': number, 'stable_id': stable, 'title': record['title'],
                                   'chapter': record['chapter'], 'reference_count': len(expected_refs),
                                   'asset': filename, 'asset_page': index + 1})
    report = {'pass': True, 'master': str(master),
              'master_sha256': hashlib.sha256(master.read_bytes()).hexdigest(),
              'figures': 116, 'source_and_generated_titles_match_appendix': True,
              'source_and_generated_reference_identity_matches': True,
              'generated_reference_mentions': sum(len(mentions(p['body'])) for p in generated.values()),
              'rendered_cross_reference_title_checks': sum(len(re.findall(r'\\xref\{FIGURE [^}]*\}', p['body'])) for p in generated.values()),
              'asset_plate_titles_verified': 116, 'asset_cross_reference_texts_verified': True,
              'assets': sorted(asset_rows, key=lambda row: row['number'])}
    if args.complete:
        measured = {}
        with fitz.open(args.complete) as document:
            report['complete_pdf_pages'] = len(document)
            for index, page in enumerate(document):
                record = pdf_plate(page)
                if record is None:
                    continue
                number = record['number']
                assert number not in measured, ('Duplicate complete plate', number)
                assert record['title'] == entries[number]['title'], ('Complete title', number, record['title'])
                assert collections.Counter(record['references']) == collections.Counter(mentions(generated[number]['body'])), ('Complete references', number)
                measured[number] = index + 1
            if args.build_dir:
                report['anchors'] = check_anchors(root, args.build_dir, document, public_number, measured)
        assert set(measured) == set(entries), ('Missing complete plates', sorted(set(entries) - set(measured)))
        ordered = [measured[n] for n in range(1, 117)]
        assert all(left < right for left, right in zip(ordered, ordered[1:])), 'Plate order does not increase'
        report.update(complete_pdf=str(args.complete), complete_pdf_sha256=hashlib.sha256(args.complete.read_bytes()).hexdigest(),
                      complete_plate_pages=measured, complete_plate_count=116,
                      all_plate_numbers_in_strict_reading_order=True,
                      all_complete_plate_titles_match_appendix=True,
                      master_page_locator_check_required=args.require_locators,
                      master_page_locator_differences={str(n): {'master': entries[n]['locator'], 'measured': measured[n]}
                                                       for n in entries if entries[n]['locator'] != measured[n]})
        if args.require_locators:
            assert not report['master_page_locator_differences'], report['master_page_locator_differences']
            l4 = [(int(match[1]), int(match[2])) for match in re.finditer(r'^\| (\d+) \| .* \| (\d+) \|$', appendix, flags=re.M)]
            assert len(l4) == 116 and dict(l4) == measured, 'L.4 page locators do not match measured pages'
            for filename in ['source_figures_15.json', 'Atlas_of_Figures_20.json']:
                contents = json.loads((root / 'atlas' / filename).read_text(encoding='utf-8'))
                figures = contents if isinstance(contents, list) else contents['figures']
                assert len(figures) == 116 and {int(row['number']): int(row['page']) for row in figures} == measured, filename
            tsv = (root / 'atlas/Atlas_of_Figures_20.tsv').read_text(encoding='utf-8').splitlines()
            figures = list(csv.DictReader(tsv[1:], delimiter='\t'))
            assert len(figures) == 116 and {int(row['number']): int(row['page']) for row in figures} == measured
            report['all_five_locator_maps_match_measured_pages'] = True
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({key: value for key, value in report.items() if key not in ('assets', 'complete_plate_pages', 'anchors')}, indent=2))


if __name__ == '__main__':
    main()
