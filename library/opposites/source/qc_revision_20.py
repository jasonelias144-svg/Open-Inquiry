#!/usr/bin/env python3
"""Current-file PDF, export, atlas, and source checks for Revision 20."""
from pathlib import Path
import csv
import hashlib
import json
import re
import subprocess
import sys
import fitz
from synchronize_atlas_pages_20 import read_plate_pages
from run_revision20_build import BUILD, MASTER, MASTER_SHA, LOCKED_MASTER, LOCKED_MASTER_SHA

ROOT = Path(__file__).resolve().parent
EDITION_NAMES = ('Complete_Master', 'Volume_I', 'Volume_II', 'Volume_III')
INSET_METHOD = ('PyMuPDF get_texttrace character glyph boxes; rendered spans '
                '(type != 3, opacity > 0), non-whitespace characters with '
                'positive-width and positive-height boxes; no word-box merging')
REPORT = {'revision': 20, 'pymupdf': fitz.VersionBind, 'mupdf': fitz.VersionFitz,
          'inset_method': INSET_METHOD, 'editions': {}, 'covers': {}, 'failures': []}


def require(condition, description):
    if not condition:
        REPORT['failures'].append(description)


def font_report(path):
    process = subprocess.run(['pdffonts', str(path)], check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    fonts = []
    for line in process.stdout.splitlines()[2:]:
        if not line.strip():
            continue
        fields = line.split()
        if len(fields) < 8:
            raise ValueError(f'Unrecognized pdffonts row: {line}')
        # The final five fields are emb, sub, uni, object, generation.
        # In particular, [-3] is the Unicode-map flag, not embedding.
        fonts.append({'name': fields[0], 'embedded': fields[-5].lower() == 'yes', 'subset': fields[-4].lower() == 'yes', 'unicode_map': fields[-3].lower() == 'yes'})
    return {'count': len(fonts), 'all_embedded': bool(fonts) and all(row['embedded'] for row in fonts), 'fonts': fonts, 'stderr': process.stderr.strip()}


def log_report(name):
    engine_path = ROOT / f'logs/{name}_xelatex.log'
    console_path = ROOT / f'logs/{name}_console.log'
    engine = engine_path.read_text(encoding='utf-8', errors='replace')
    console = console_path.read_text(encoding='utf-8', errors='replace')
    overfull = [{'kind': match.group(1), 'points': float(match.group(2))} for match in re.finditer(r'Overfull \\([hv]box) \(([0-9.]+)pt too (?:wide|high)\)', engine)]
    warnings = []
    for match in re.finditer(r'(?m)^(?:LaTeX(?: Font)?|Package [^\n]+?) Warning:.*(?:\n(?:\([^\n]+?\)[^\n]*|[ \t]+[^\n]*))*', engine):
        warnings.append(match.group(0))
    return {
        'engine_log': str(engine_path.relative_to(ROOT)),
        'console_log': str(console_path.relative_to(ROOT)),
        'completed': 'Output written on ' in engine and 'Output written on ' in console,
        'error_lines': re.findall(r'(?m)^!.*$', engine + '\n' + console),
        'missing_character_count': engine.count('Missing character:'),
        'overfull_boxes': overfull,
        'overfull_boxes_over_1pt': sum(row['points'] > 1.0 for row in overfull),
        'font_substitution_warning': bool(re.search(r'LaTeX Font Warning|Some font shapes were not available', engine)),
        'undefined_reference_warning': bool(re.search(r'There were undefined references|Reference .* undefined', engine)),
        'rerun_required_warning': bool(re.search(r'Rerun to get cross-references right|Rerun to get /PageLabels entry', engine)),
        'warnings': warnings,
    }


def expected_figures(atlas, name):
    if name == 'Complete_Master':
        return set(range(1, 117))
    bounds = {'Volume_I': (1, 49), 'Volume_II': (50, 99), 'Volume_III': (100, 132)}
    low, high = bounds[name]
    numbers = set()
    for item in atlas['figures']:
        match = re.match(r'^(\d+)', str(item['chapter']))
        if match and low <= int(match.group(1)) <= high:
            numbers.add(item['number'])
        elif not match and name == 'Volume_III':
            numbers.add(item['number'])
    return numbers


def visible_character_insets(page):
    """Measure rendered character boxes without version-sensitive word grouping.

    This is a text-margin check. It does not claim to measure all vector ink or
    replace the separate visual and line/text-overlap inspections.
    """
    rect = page.rect
    for span in page.get_texttrace():
        if span['type'] == 3 or span.get('opacity', 1.0) <= 0:
            continue
        for unicode_value, glyph_id, origin, box in span['chars']:
            character = chr(unicode_value)
            if character.isspace():
                continue
            x0, y0, x1, y1 = box
            if x1 <= x0 or y1 <= y0:
                continue
            inset = min(x0 - rect.x0, y0 - rect.y0, rect.x1 - x1, rect.y1 - y1)
            yield character, inset, box


def inspect_edition(name, atlas):
    path = BUILD / f'{name}.pdf'
    page_count, figure_pages = read_plate_pages(path)
    violations = []
    minimum_inset = float('inf')
    visible_character_count = 0
    letter_size = True
    with fitz.open(path) as document:
        metadata = document.metadata
        first_pages = '\n'.join(document[index].get_text() for index in range(min(len(document), 70)))
        for page_number, page in enumerate(document, 1):
            rect = page.rect
            letter_size &= abs(rect.width - 612) < 0.05 and abs(rect.height - 792) < 0.05
            for character, inset, box in visible_character_insets(page):
                visible_character_count += 1
                minimum_inset = min(minimum_inset, inset)
                if inset < 36.0 - 0.01:
                    violations.append({'page': page_number, 'character': character,
                                       'inset_pt': round(inset, 3), 'bbox': list(box)})
        fonts = font_report(path)
        logs = log_report(name)
        metrics = {
            'pages': page_count,
            'pdf_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
            'letter_size': bool(letter_size),
            'author_metadata': metadata.get('author', ''),
            'cc0_page2': 'Dedicated to the public domain' in document[1].get_text() and 'CC0' in document[1].get_text(),
            'xmp_cc0_url': 'creativecommons.org/publicdomain/zero/1.0' in document.get_xml_metadata(),
            'machine_note_version20': bool(re.search(r'Version\s+20,\s+2026-11-20', first_pages)),
            'machine_note_master_sha': MASTER_SHA in re.sub(r'\s+', '', first_pages),
            'machine_note_master_filename': MASTER.name in re.sub(r'\s+', '', first_pages),
            'min_visible_character_inset_pt': round(minimum_inset, 3),
            'visible_characters_measured': visible_character_count,
            'visible_characters_beyond_36pt_inset': len(violations),
            'inset_violation_sample': violations[:20],
            'fonts': fonts,
            'final_logs': logs,
            'figure_count': len(figure_pages),
            'figure_numbers': sorted(figure_pages),
        }
    REPORT['editions'][name] = metrics
    label = 'Complete' if name == 'Complete_Master' else name
    published = ROOT / f'pdf/AMTO_Revision_20_{label}.pdf'
    require(published.is_file() and hashlib.sha256(published.read_bytes()).hexdigest() == metrics['pdf_sha256'], f'{name}: published PDF differs from the checked build PDF')
    require(letter_size, f'{name}: pages are not all US Letter')
    require(metadata.get('author', '') == '', f'{name}: author metadata is not empty')
    require(metrics['cc0_page2'], f'{name}: page 2 public-domain notice is missing')
    require(metrics['xmp_cc0_url'], f'{name}: CC0 XMP license URL is missing')
    require(metrics['machine_note_version20'] and metrics['machine_note_master_sha'], f'{name}: machine note does not identify Revision 20 and its exact master checksum')
    require(metrics['machine_note_master_filename'], f'{name}: machine note does not identify the selected master filename')
    require(visible_character_count > 0 and not violations, f'{name}: rendered character boxes lie outside the 36-point inset, or none were measured')
    require(fonts['all_embedded'], f'{name}: a font is not embedded')
    require(logs['completed'], f'{name}: final engine/console logs do not both record successful output')
    require(not logs['error_lines'], f'{name}: final TeX log contains an error')
    require(logs['missing_character_count'] == 0, f'{name}: missing character in final engine log')
    require(logs['overfull_boxes_over_1pt'] == 0, f'{name}: overfull box exceeds 1 point')
    require(not logs['font_substitution_warning'], f'{name}: font substitution warning')
    require(not logs['undefined_reference_warning'] and not logs['rerun_required_warning'], f'{name}: unresolved references or rerun required')
    require(set(figure_pages) == expected_figures(atlas, name), f'{name}: printed figure inventory differs from the atlas chapter coverage')
    print(f'{name}: {page_count} pages, {len(figure_pages)} plates, all fonts embedded={fonts["all_embedded"]}, minimum visible-character inset={minimum_inset:.3f}pt', flush=True)
    return figure_pages


def inspect_covers():
    for label in ('Complete', 'Volume_I', 'Volume_II', 'Volume_III'):
        path = ROOT / f'pdf/AMTO_Revision_20_{label}_Front_Cover.pdf'
        with fitz.open(path) as document:
            metrics = {'pages': len(document), 'pdf_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'letter_size': all(abs(page.rect.width - 612) < .05 and abs(page.rect.height - 792) < .05 for page in document), 'author_metadata': document.metadata.get('author', ''), 'fonts': font_report(path)}
        REPORT['covers'][label] = metrics
        require(metrics['pages'] == 1 and metrics['letter_size'], f'{label}: front cover must be one US Letter page')
        require(metrics['author_metadata'] == '', f'{label}: front-cover author metadata is not empty')
        require(metrics['fonts']['all_embedded'], f'{label}: front-cover fonts are not all embedded')


def inspect_sources_and_exports():
    master_bytes = MASTER.read_bytes()
    digest = hashlib.sha256(master_bytes).hexdigest()
    REPORT['master_sha256'] = digest
    REPORT['master_file'] = str(MASTER.relative_to(ROOT)) if MASTER.is_relative_to(ROOT) else str(MASTER)
    REPORT['locked_master_sha256'] = hashlib.sha256(LOCKED_MASTER.read_bytes()).hexdigest()
    REPORT['final_master_mode'] = MASTER != LOCKED_MASTER.resolve()
    require(REPORT['locked_master_sha256'] == LOCKED_MASTER_SHA, 'Locked Master 20 differs from the supplied input')
    require(digest == MASTER_SHA, 'Selected Master 20 checksum does not match the configured authoritative master')
    master = master_bytes.decode('utf-8')
    require(len(re.findall(r'^CHAPTER \d+\s*$', master, re.M)) == 132, 'Master does not contain 132 chapter headings')
    require(len(re.findall(r'^APPENDIX [A-M]\s*$', master, re.M)) == 13, 'Master does not contain Appendices A-M')
    machine = (ROOT / 'text/A_Mathematical_Theory_of_Opposites_20.md').read_text(encoding='utf-8')
    recovered = re.sub(r'\ASPDX-License-Identifier: CC0-1.0\n<!-- MACHINE_NOTE_BEGIN -->.*?<!-- MACHINE_NOTE_END -->\n\n', '', machine, flags=re.S)
    recovered = re.sub(r'<!-- FIGURE_INSERT_BEGIN \d+ -->\n.*?<!-- FIGURE_INSERT_END \d+ -->\n', '', recovered, flags=re.S)
    REPORT['machine_export'] = {'exact_master_recovery': recovered.encode('utf-8') == master_bytes, 'recovered_master_sha256': hashlib.sha256(recovered.encode('utf-8')).hexdigest(), 'figure_blocks': len(re.findall(r'<!-- FIGURE_INSERT_BEGIN \d+ -->', machine))}
    require(REPORT['machine_export']['exact_master_recovery'], 'Machine-readable text does not recover the exact master bytes')
    require(REPORT['machine_export']['figure_blocks'] == 116, 'Machine-readable text does not contain 116 figure blocks')
    glossary = master.split('\nAPPENDIX I\n', 1)[1].split('\nAPPENDIX J\n', 1)[0]
    glossary_count = len(re.findall(r'^(?:\*\*)?([A-Z][A-Za-z0-9 /()\-]+?)(?:\*\*)?\s+—\s+(.+)$', glossary, re.M))
    REPORT['glossary_entries'] = glossary_count
    require(glossary_count == 119, 'Glossary count differs from 119')
    exports_report = json.loads((ROOT / 'reports/EXPORTS_CHECK_20.json').read_text(encoding='utf-8'))
    require(exports_report['glossary_entries'] == glossary_count, 'Export report glossary count differs from independently counted entries')
    machine_report = json.loads((ROOT / 'reports/MACHINE_TEXT_CHECK_20.json').read_text(encoding='utf-8'))
    require(machine_report['version'] == 20 and machine_report['master_sha256'] == digest and machine_report['recovered_master_sha256'] == digest, 'Machine export report is stale or inconsistent')
    require(machine_report.get('master_file') == MASTER.name, 'Machine export report does not identify the selected master filename')
    note_text = machine.split('<!-- MACHINE_NOTE_END -->', 1)[0]
    require('`' + MASTER.name + '`' in note_text, 'Machine-readable note does not identify the selected master filename as Markdown code')
    require((ROOT / 'LICENSE').is_file() and (ROOT / 'LICENSE').stat().st_size > 1000, 'Full LICENSE file is missing')
    manifest = json.loads((BUILD / 'build_manifest.json').read_text(encoding='utf-8'))
    require(manifest['publication'] == 'primary complete work plus supplemental three-volume print', 'Publication metadata differs from the approved value')


def inspect_atlas(atlas, complete_pages):
    expected = set(range(1, 117))
    require(str(atlas['version']) == '20', 'Atlas JSON revision is stale')
    require(len(atlas['figures']) == 116 and {row['number'] for row in atlas['figures']} == expected, 'Atlas JSON figure inventory mismatch')
    require(all(complete_pages.get(row['number']) == row['page'] for row in atlas['figures']), 'Atlas JSON pages do not match the final complete PDF')
    require(len(atlas['operations']) == 70, 'Atlas does not contain 70 operations')
    op5 = [row for row in atlas['operations'] if int(row['id']) == 5]
    require(len(op5) == 1 and op5[0]['name'] == 'Aggregation and Thresholding', 'Atlas operation 5 has the wrong name')
    mapping = json.loads((ROOT / 'atlas/figure_mapping_15.json').read_text(encoding='utf-8'))
    require(next(row for row in mapping['operations'] if int(row['id']) == 5)['name'] == 'Aggregation and Thresholding', 'Figure mapping operation 5 has the wrong name')
    lines = (ROOT / 'atlas/Atlas_of_Figures_20.tsv').read_text(encoding='utf-8').splitlines()
    require(lines[0] == 'SPDX-License-Identifier: CC0-1.0', 'Atlas TSV license header is missing')
    rows = list(csv.DictReader(lines[1:], delimiter='\t'))
    require(len(rows) == 116 and {int(row['number']) for row in rows} == expected, 'Atlas TSV figure inventory mismatch')
    require(all(complete_pages.get(int(row['number'])) == int(row['page']) for row in rows), 'Atlas TSV pages do not match the final complete PDF')
    locators = json.loads((ROOT / 'reports/FIGURE_PAGE_LOCATORS_20.json').read_text(encoding='utf-8'))
    require({int(k): v for k, v in locators['physical_pages'].items()} == complete_pages, 'Generated atlas overlay report does not match the final complete PDF')
    require(locators['complete_pdf_pages'] == REPORT['editions']['Complete_Master']['pages'], 'Generated locator report has a stale complete-PDF page count')
    if REPORT['final_master_mode']:
        overlay = json.loads((ROOT / 'reports/ATLAS_OVERLAY_CHECK_20.json').read_text(encoding='utf-8'))
        require(overlay['final_master_mode'] and overlay['pass'] and overlay['zero_locator_changes'], 'Final-master build did not prove a zero-change atlas overlay')
        require({int(k): v for k, v in overlay['initial_measured_pages'].items()} == complete_pages, 'Final-master initial measured locator map differs from the delivered PDF')
        require(overlay['master_sha256'] == MASTER_SHA, 'Atlas overlay proof is for a different selected master')
        REPORT['final_overlay_zero_changes'] = overlay['zero_locator_changes']
        process = subprocess.run([sys.executable, '-I', str(ROOT / 'tools/atlas_writeback.py'),
                                  '--verify', str(LOCKED_MASTER), str(MASTER),
                                  str(ROOT / 'reports/FIGURE_PAGE_LOCATORS_20.json')],
                                 text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        REPORT['final_master_atlas_verification'] = {'returncode': process.returncode,
                                                     'output': process.stdout.strip()}
        require(process.returncode == 0, 'Final master differs beyond Appendix L pages or its 232 locators differ from the PDF')
    REPORT['complete_figure_pages'] = complete_pages
    REPORT['atlas_pages_match_pdf'] = all(complete_pages.get(row['number']) == row['page'] for row in atlas['figures'])


def main():
    atlas = json.loads((ROOT / 'atlas/Atlas_of_Figures_20.json').read_text(encoding='utf-8'))
    inspect_sources_and_exports()
    complete_pages = None
    for name in EDITION_NAMES:
        pages = inspect_edition(name, atlas)
        if name == 'Complete_Master':
            complete_pages = pages
    inspect_atlas(atlas, complete_pages)
    inspect_covers()
    REPORT['pass'] = not REPORT['failures']
    (ROOT / 'reports/QC_REVISION_20.json').write_text(json.dumps(REPORT, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    if REPORT['failures']:
        for failure in REPORT['failures']:
            print('FAIL:', failure, file=sys.stderr)
        raise SystemExit(1)
    print('QC REVISION 20 PASSED: four editions, four covers, master recovery, 119 glossary terms, and all 116 atlas locators.', flush=True)


if __name__ == '__main__':
    main()
