#!/usr/bin/env python3
"""Rebuild Revision 19 with an explicitly selected, checksum-locked master.

The release default is switched to Master_19_final only after the authorized
Appendix L writeback. Patch verification always targets the original Master 19.
No dependency installation or network request is performed by this runner.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import argparse
import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import fitz
from synchronize_atlas_pages_19 import read_plate_pages

ROOT = Path(__file__).resolve().parent
REVISION = 19
LOCKED_MASTER = ROOT / 'source/A_Mathematical_Theory_of_Opposites_Master_19.txt'
LOCKED_MASTER_SHA = '0c539eae3052ee44ea653a42a5fee99e454c2c96c8cfcf0b15af96123da8b53c'
# K6 changes these two release defaults, never the locked input above.
DEFAULT_MASTER_REL = 'source/A_Mathematical_Theory_of_Opposites_Master_19_final.txt'
DEFAULT_MASTER_SHA = '04c02870bc4dd8671e6c6a8d2ca13792166c4d9a734dcae607dffb52ca47a6a8'
MASTER = (ROOT / os.environ.get('AMTO_MASTER', DEFAULT_MASTER_REL)).resolve()
MASTER_SHA = os.environ.get('AMTO_MASTER_SHA256', DEFAULT_MASTER_SHA)
BUILD = (ROOT / os.environ.get('AMTO_BUILD_DIR', 'build')).resolve()
LOGS = ROOT / 'logs'
PYTHON = sys.executable
NAMES = ('Volume_I', 'Volume_II', 'Volume_III', 'Complete_Master')
JOBS = max(1, min(4, int(os.environ.get('AMTO_BUILD_JOBS', '2'))))
MACHINE_NOTE = (ROOT / os.environ.get('AMTO_MACHINE_NOTE', 'machine_note_template_19.md')).resolve()
BUILD_ENV = dict(os.environ, AMTO_REVISION='19', AMTO_MASTER=str(MASTER),
                 AMTO_MASTER_SHA256=MASTER_SHA, AMTO_MACHINE_NOTE=str(MACHINE_NOTE),
                 AMTO_BUILD_DIR=str(BUILD))


def relative(path):
    """Readable paths for reports, including an optional external proof directory."""
    try:
        return str(Path(path).relative_to(ROOT))
    except ValueError:
        return str(path)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def invoke(command, label, cwd=ROOT):
    """Retain complete output and pass the Revision 19 interface to every helper."""
    log = LOGS / f'{label}.console.log'
    print(f'RUN {label}: {" ".join(str(x) for x in command)}', flush=True)
    start = time.monotonic()
    with log.open('w', encoding='utf-8') as handle:
        process = subprocess.run(command, cwd=cwd, env=BUILD_ENV,
                                 stdout=handle, stderr=subprocess.STDOUT)
    if process.returncode:
        tail = log.read_text(encoding='utf-8', errors='replace')[-6000:]
        raise RuntimeError(f'{label} failed ({process.returncode}); complete output: {relative(log)}\n{tail}')
    print(f'PASS {label} ({time.monotonic() - start:.1f}s)', flush=True)
    return log


def verify_selected_master(label):
    if digest(LOCKED_MASTER) != LOCKED_MASTER_SHA:
        raise ValueError('The supplied locked Master 19 has changed')
    if digest(MASTER) != MASTER_SHA:
        raise ValueError(f'Selected master checksum mismatch: {relative(MASTER)}')
    if MASTER != LOCKED_MASTER.resolve():
        log = invoke([PYTHON, '-I', 'tools/atlas_writeback.py', '--verify',
                      str(LOCKED_MASTER), str(MASTER),
                      'reports/FIGURE_PAGE_LOCATORS_19.json'], label)
        print(log.read_text(encoding='utf-8'), end='', flush=True)


def selected_master_page_maps():
    text = MASTER.read_text(encoding='utf-8').split('\nAPPENDIX L\n', 1)[1].split('\nAPPENDIX M\n', 1)[0]
    patterns = {'master_L2': r'^Figure (\d+)\..*, page (\d+)\.',
                'master_L4': r'^\| (\d+) \| .* \| (\d+) \|$'}
    result = {}
    for name, pattern in patterns.items():
        pairs = [(int(n), int(page)) for n, page in re.findall(pattern, text, re.M)]
        if len(pairs) != 116 or {n for n, _ in pairs} != set(range(1, 117)):
            raise ValueError(f'{name} does not contain exactly 116 unique locators')
        result[name] = dict(pairs)
    return result


def atlas_page_maps():
    result = {}
    for name in ('source_figures_15.json', 'Atlas_of_Figures_19.json'):
        data = json.loads((ROOT / 'atlas' / name).read_text(encoding='utf-8'))
        rows = data if isinstance(data, list) else data['figures']
        pairs = [(int(row['number']), int(row['page'])) for row in rows]
        if len(pairs) != 116 or {n for n, _ in pairs} != set(range(1, 117)):
            raise ValueError(f'{name} does not contain exactly 116 unique locators')
        result[name] = dict(pairs)
    lines = (ROOT / 'atlas/Atlas_of_Figures_19.tsv').read_text(encoding='utf-8').splitlines()
    rows = list(csv.DictReader(lines[1:], delimiter='\t'))
    pairs = [(int(row['number']), int(row['page'])) for row in rows]
    if len(pairs) != 116 or {n for n, _ in pairs} != set(range(1, 117)):
        raise ValueError('Atlas_of_Figures_19.tsv does not contain exactly 116 unique locators')
    result['Atlas_of_Figures_19.tsv'] = dict(pairs)
    return result


def page_differences(expected, measured):
    return {str(n): {'expected': expected.get(n), 'measured': measured.get(n)}
            for n in sorted(set(expected) | set(measured)) if expected.get(n) != measured.get(n)}


def write_overlay_check(report, failure=None):
    if failure:
        report['pass'] = False
        report['failure'] = failure
    (ROOT / 'reports/ATLAS_OVERLAY_CHECK_19.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    if failure:
        raise RuntimeError(failure)


def refresh_build_assets():
    """Fresh packages use a symlink; extracted historical build trees may use a copy."""
    target = BUILD / 'assets'
    if target.is_symlink():
        if target.resolve() != (ROOT / 'assets').resolve():
            raise RuntimeError(f'{relative(target)} points outside this package assets directory')
    elif not target.exists():
        target.symlink_to(os.path.relpath(ROOT / 'assets', BUILD), target_is_directory=True)
    elif target.is_dir():
        # Refresh copies so a previously extracted build never uses stale plates.
        shutil.copytree(ROOT / 'assets', target, dirs_exist_ok=True)
    else:
        raise RuntimeError(f'{relative(target)} must be an assets directory or symlink')


def initialize():
    if os.environ.get('AMTO_REVISION', '19') != '19':
        raise ValueError('run_revision19_build.py requires AMTO_REVISION=19')
    for directory in ('logs', 'reports', 'text', 'pdf', 'covers'):
        (ROOT / directory).mkdir(exist_ok=True)
    BUILD.mkdir(parents=True, exist_ok=True)
    verify_selected_master('atlas_only_verify_before_build_19')
    if not MACHINE_NOTE.is_file():
        raise RuntimeError(f'Machine-note template is missing: {relative(MACHINE_NOTE)}')
    for program in ('xelatex', 'pdflatex', 'pandoc', 'pdffonts'):
        if shutil.which(program) is None:
            raise RuntimeError(f'Required program is not installed or not on PATH: {program}')
    for name in ('Atlas_of_Figures_19.json', 'Atlas_of_Figures_19.tsv'):
        if not (ROOT / 'atlas' / name).is_file():
            raise RuntimeError(f'Required current atlas is missing: atlas/{name}')
    refresh_build_assets()
    versions = {'revision': 19, 'python': sys.version, 'python_executable': PYTHON,
                'jobs': JOBS, 'pymupdf': fitz.VersionBind, 'mupdf': fitz.VersionFitz,
                'master_file': relative(MASTER), 'master_sha256': MASTER_SHA,
                'locked_master_sha256': LOCKED_MASTER_SHA,
                'machine_note': relative(MACHINE_NOTE), 'build_directory': relative(BUILD)}
    for program in ('xelatex', 'pdflatex', 'pandoc', 'pdffonts'):
        option = '-v' if program == 'pdffonts' else '--version'
        output = subprocess.run([program, option], cwd=ROOT, env=BUILD_ENV, text=True,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True).stdout
        versions[program] = {'executable': shutil.which(program), 'version': output.strip()}
        print(output.splitlines()[0], flush=True)
    print(f'PyMuPDF {fitz.VersionBind}; MuPDF {fitz.VersionFitz}', flush=True)
    # Record the fonts actually selected for the book; no installation.
    for key, family, tex_filename in (
            ('stix_two_math', 'STIX Two Math', 'STIXTwoMath-Regular.otf'),
            ('dejavu_serif', 'DejaVu Serif', None)):
        record = {'family': family}
        font_path = ''
        if tex_filename and shutil.which('kpsewhich'):
            located = subprocess.run(['kpsewhich', tex_filename], env=BUILD_ENV,
                                     text=True, stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE)
            if located.returncode == 0:
                font_path = located.stdout.strip()
                record['resolved_by'] = 'kpsewhich'
        if not font_path and shutil.which('fc-match'):
            located = subprocess.run(['fc-match', '-f', '%{file}', family],
                                     env=BUILD_ENV, text=True, stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE, check=True)
            font_path = located.stdout.strip()
            record['resolved_by'] = 'fontconfig'
        if font_path and Path(font_path).is_file():
            record['file'] = font_path
            record['sha256'] = digest(font_path)
            try:
                from fontTools.ttLib import TTFont
                with TTFont(font_path) as face:
                    record['version'] = sorted({entry.toUnicode() for entry in face['name'].names if entry.nameID == 5})
            except (ImportError, OSError, KeyError) as error:
                record['version_read_note'] = type(error).__name__
        else:
            record['resolution_note'] = 'No local font file resolved by the available inspection tools'
        versions[key] = record
    (ROOT / 'reports/BUILD_ENVIRONMENT_19.json').write_text(json.dumps(versions, indent=2) + '\n', encoding='utf-8')


def prepare():
    for name in ('TOO_taijitu_upright_11', 'TOO_taijitu_construction_plate_11'):
        invoke(['xelatex', '-interaction=nonstopmode', '-halt-on-error', name + '.tex'],
               'asset_' + name, ROOT / 'assets')
    invoke([PYTHON, 'build_covers_15.py'], 'covers')
    invoke([PYTHON, 'figures/rebuild_all_figures.py', '--jobs', str(JOBS)], 'figure_source_build')
    invoke([PYTHON, 'figures/rebuild_public_19.py'], 'figure_public_build')
    invoke([PYTHON, 'figures/audit_labels_08.py'], 'figure_label_audit')
    regenerate('prepare')


def regenerate(label):
    refresh_build_assets()
    invoke([PYTHON, 'tools/synchronize_figure_records_19.py', '--write'],
           f'figure_records_{label}_19')
    invoke([PYTHON, 'TOO_retypeset_pipeline_15.py'], f'pipeline_{label}')
    invoke([PYTHON, 'generate_machine_exports_15.py'], f'exports_{label}')


def build_pdf(name, phase, clean=False):
    if clean:
        for suffix in ('.aux', '.toc', '.out', '.log', '.pdf', '.lof', '.lot', '.xdv', '.synctex.gz'):
            (BUILD / (name + suffix)).unlink(missing_ok=True)
    markdown = BUILD / f'{name}.md'
    extra = []
    if name == 'Complete_Master':
        markdown = BUILD / 'Complete_Master_math.md'
        extra = ['--template=too_latex_template.tex']
    command = [
        'pandoc', str(markdown), '-f', 'markdown+raw_tex+tex_math_single_backslash+autolink_bare_uris',
        '-t', 'latex', '-s', '--number-sections', *extra,
        '-V', 'documentclass=book', '-V', 'classoption=twoside,openany', '-V', 'fontsize=11pt',
        '-V', 'geometry:paperwidth=8.5in', '-V', 'geometry:paperheight=11in',
        '-V', 'geometry:inner=1.20in', '-V', 'geometry:outer=0.88in',
        '-V', 'geometry:top=0.95in', '-V', 'geometry:bottom=0.94in',
        '--include-in-header=' + str(BUILD / 'header.tex'), '-o', str(BUILD / f'{name}.tex'),
    ]
    invoke(command, f'{name}_{phase}_pandoc')
    invoke([PYTHON, 'typeset_adjustments_15.py', str(BUILD / f'{name}.tex')], f'{name}_{phase}_adjustments')
    invoke([PYTHON, 'postprocess_layout_19.py', str(BUILD / f'{name}.tex')], f'{name}_{phase}_layout19')
    final_console = None
    for pass_number in range(1, 4):
        final_console = invoke(['xelatex', '-interaction=nonstopmode', '-halt-on-error', name + '.tex'],
                               f'{name}_{phase}_pass{pass_number}', BUILD)
    with fitz.open(BUILD / (name + '.pdf')) as document:
        page_count = len(document)
    print(f'BUILT {name} {phase}: {page_count} pages, three XeLaTeX passes', flush=True)
    return {'name': name, 'phase': phase, 'pages': page_count, 'console': relative(final_console)}


def batched(names, phase, clean=False):
    result = {}
    with ThreadPoolExecutor(max_workers=JOBS) as executor:
        futures = {executor.submit(build_pdf, name, phase, clean): name for name in names}
        for future in as_completed(futures):
            value = future.result()
            result[value['name']] = value
    return result


def publish_outputs(results):
    for name in NAMES:
        label = 'Complete' if name == 'Complete_Master' else name
        source_pdf = BUILD / (name + '.pdf')
        shutil.copy2(source_pdf, ROOT / f'pdf/AMTO_Revision_19_{label}.pdf')
        results[name]['pdf_sha256'] = digest(source_pdf)
        shutil.copy2(BUILD / (name + '.log'), LOGS / f'{name}_xelatex.log')
        shutil.copy2(ROOT / results[name]['console'], LOGS / f'{name}_console.log')
        cover = ROOT / f'covers/{label}_Front_Cover_15.pdf'
        if not cover.is_file():
            raise RuntimeError(f'Cover was not built: {relative(cover)}')
        shutil.copy2(cover, ROOT / f'pdf/AMTO_Revision_19_{label}_Front_Cover.pdf')


def typeset():
    # A typeset-only pass must pick up current source/layout helpers without
    # recompiling plates or covers, and must never reuse another master's text.
    final_mode = MASTER != LOCKED_MASTER.resolve()
    expected_maps = {**selected_master_page_maps(), **atlas_page_maps()}
    overlay_check = {'revision': 19, 'master_file': relative(MASTER), 'master_sha256': MASTER_SHA,
                     'final_master_mode': final_mode, 'zero_change_required': final_mode,
                     'input_locator_maps': expected_maps, 'iterations': [], 'pass': None}
    regenerate('typeset')
    result = batched(NAMES, 'initial', clean=True)
    initial_pages = read_plate_pages(BUILD / 'Complete_Master.pdf')[1]
    initial_mismatches = {name: page_differences(pages, initial_pages) for name, pages in expected_maps.items()}
    overlay_check.update(initial_measured_pages=initial_pages,
                         initial_mismatches=initial_mismatches,
                         initial_measured_matches_selected_master=not any(initial_mismatches[name] for name in ('master_L2', 'master_L4')),
                         initial_measured_matches_input_atlas=not any(initial_mismatches[name] for name in expected_maps if name not in ('master_L2', 'master_L4')))
    write_overlay_check(overlay_check)
    if final_mode and any(initial_mismatches.values()):
        write_overlay_check(overlay_check, 'Final-master initial PDF locators differ from the selected master or input atlas; no overlay repair is permitted')
    overlay_iterations = 0
    for overlay_iterations in range(1, 4):
        before = read_plate_pages(BUILD / 'Complete_Master.pdf')[1]
        previous_atlas = atlas_page_maps()
        invoke([PYTHON, 'synchronize_atlas_pages_19.py'], f'atlas_sync_{overlay_iterations}')
        synchronized_atlas = atlas_page_maps()
        locator_changes = {name: page_differences(previous_atlas[name], pages) for name, pages in synchronized_atlas.items()}
        iteration = {'number': overlay_iterations, 'locator_changes_by_file': locator_changes}
        overlay_check['iterations'].append(iteration)
        if final_mode and any(locator_changes.values()):
            write_overlay_check(overlay_check, 'Final-master atlas synchronization changed locator values; K6 requires a zero-change overlay')
        unaffected = {name: (BUILD / f'{name}.md').read_bytes() for name in ('Volume_I', 'Volume_II')}
        regenerate(f'overlay_{overlay_iterations}')
        names = ['Volume_III', 'Complete_Master']
        names.extend(name for name, content in unaffected.items() if content != (BUILD / f'{name}.md').read_bytes())
        result.update(batched(names, f'overlay_{overlay_iterations}'))
        after = read_plate_pages(BUILD / 'Complete_Master.pdf')[1]
        iteration['physical_page_changes_after_rebuild'] = page_differences(before, after)
        iteration['regeneration_locator_changes_by_file'] = {name: page_differences(synchronized_atlas[name], pages) for name, pages in atlas_page_maps().items()}
        if final_mode and (iteration['physical_page_changes_after_rebuild'] or any(iteration['regeneration_locator_changes_by_file'].values())):
            write_overlay_check(overlay_check, 'Final-master overlay rebuild changed physical pages or locator values; K6 requires no change')
        write_overlay_check(overlay_check)
        if before == after:
            print(f'ATLAS OVERLAY STABLE after {overlay_iterations} rebuild(s)', flush=True)
            break
        print('ATLAS LOCATORS MOVED; rebuilding from the new physical pages', flush=True)
    else:
        raise RuntimeError('Atlas page overlay did not converge after three rebuilds')
    overlay_check['final_measured_pages'] = after
    overlay_check['zero_locator_changes'] = (not any(initial_mismatches.values()) and
        all(not any(row['locator_changes_by_file'].values()) and
            not row.get('physical_page_changes_after_rebuild') and
            not any(row.get('regeneration_locator_changes_by_file', {}).values())
            for row in overlay_check['iterations']))
    overlay_check['pass'] = not final_mode or overlay_check['zero_locator_changes']
    write_overlay_check(overlay_check)
    if final_mode:
        print('K6 FINAL OVERLAY VERIFIED: initial PDF = both master locator sets = all input atlases; zero locator changes on synchronization and rebuild.', flush=True)
    verify_selected_master('atlas_only_verify_after_build_19')
    publish_outputs(result)
    report = {'revision': 19, 'master_file': relative(MASTER), 'master_sha256': MASTER_SHA,
              'locked_master_sha256': LOCKED_MASTER_SHA,
              'final_master_mode': final_mode,
              'initial_measured_locators_match_final_master': overlay_check['initial_measured_matches_selected_master'],
              'initial_measured_locators_match_input_atlas': overlay_check['initial_measured_matches_input_atlas'],
              'zero_locator_changes': overlay_check['zero_locator_changes'],
              'atlas_overlay_report': 'reports/ATLAS_OVERLAY_CHECK_19.json',
              'overlay_iterations': overlay_iterations, 'editions': result}
    (ROOT / 'reports/BUILD_RESULT_19.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    invoke([PYTHON, 'qc_revision_19.py'], 'qc_revision_19')
    print((LOGS / 'qc_revision_19.console.log').read_text(encoding='utf-8'), end='', flush=True)
    placement_log = invoke([PYTHON, 'tools/verify_plate_sections_19.py', '--build-dir',
                            str(BUILD), '--require-match'], 'plate_sections_19')
    print(placement_log.read_text(encoding='utf-8'), end='', flush=True)
    for tool, label, report_name in (
            ('verify_short_tables_19.py', 'short_tables_19', 'SHORT_TABLE_CHECK_19.json'),
            ('verify_source_layout_19.py', 'source_layout_19', 'SOURCE_LAYOUT_CHECK_19.json'),
            ('verify_inline_diagrams_19.py', 'inline_diagrams_19', 'INLINE_DIAGRAM_CHECK_19.json')):
        check_log = invoke([PYTHON, 'tools/' + tool, '--build-dir', str(BUILD),
                            '--require-match'], label)
        shutil.copy2(BUILD / report_name, ROOT / 'reports' / report_name)
        print(check_log.read_text(encoding='utf-8'), end='', flush=True)
    gap_log = invoke([PYTHON, 'tools/verify_anchor_gaps_19.py', '--build-dir',
                      str(BUILD), '--require-match'], 'anchor_gap_19')
    shutil.copy2(BUILD / 'ANCHOR_GAP_CHECK_19.json', ROOT / 'reports/ANCHOR_GAP_CHECK_19.json')
    shutil.copy2(gap_log, ROOT / 'reports/ANCHOR_GAPS_19.txt')
    print(gap_log.read_text(encoding='utf-8'), end='', flush=True)
    print('Revision 19 build and core QC passed; independent layout and visual reports are separate.', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('all', 'prepare', 'typeset'), default='all', nargs='?')
    arguments = parser.parse_args()
    initialize()
    if arguments.mode in ('all', 'prepare'):
        prepare()
    if arguments.mode in ('all', 'typeset'):
        typeset()


if __name__ == '__main__':
    main()
