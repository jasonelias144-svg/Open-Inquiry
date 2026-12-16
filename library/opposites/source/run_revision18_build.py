#!/usr/bin/env python3
"""Rebuild the four Revision 18 editions, current exports, covers, and final logs."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import fitz
from synchronize_atlas_pages_18 import read_plate_pages

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / 'build'
LOGS = ROOT / 'logs'
PYTHON = sys.executable
NAMES = ('Volume_I', 'Volume_II', 'Volume_III', 'Complete_Master')
MASTER = ROOT / 'source/A_Mathematical_Theory_of_Opposites_Master_18.txt'
MASTER_SHA = '5b98112deb48458d89375e034e98ee1caedf0e0d674cad7666e34bb592123c43'
JOBS = max(1, min(4, int(os.environ.get('AMTO_BUILD_JOBS', '2'))))


def invoke(command, label, cwd=ROOT):
    """Retain complete output for every helper and command, including failures."""
    log = LOGS / f'{label}.console.log'
    print(f'RUN {label}: {" ".join(str(x) for x in command)}', flush=True)
    start = time.monotonic()
    with log.open('w', encoding='utf-8') as handle:
        process = subprocess.run(command, cwd=cwd, stdout=handle, stderr=subprocess.STDOUT)
    if process.returncode:
        tail = log.read_text(encoding='utf-8', errors='replace')[-6000:]
        raise RuntimeError(f'{label} failed ({process.returncode}); complete output: {log.relative_to(ROOT)}\n{tail}')
    print(f'PASS {label} ({time.monotonic() - start:.1f}s)', flush=True)
    return log


def initialize():
    for directory in ('build', 'logs', 'reports', 'text', 'pdf', 'covers'):
        (ROOT / directory).mkdir(exist_ok=True)
    if hashlib.sha256(MASTER.read_bytes()).hexdigest() != MASTER_SHA:
        raise ValueError('Master 18 checksum does not match the supplied authoritative text')
    for program in ('xelatex', 'pdflatex', 'pandoc', 'pdffonts'):
        if shutil.which(program) is None:
            raise RuntimeError(f'Required program is not installed or not on PATH: {program}')
    asset_link = BUILD / 'assets'
    if asset_link.is_symlink():
        if asset_link.resolve() != (ROOT / 'assets').resolve():
            asset_link.unlink()
            asset_link.symlink_to('../assets', target_is_directory=True)
    elif not asset_link.exists():
        asset_link.symlink_to('../assets', target_is_directory=True)
    elif not asset_link.is_dir():
        raise RuntimeError('build/assets must resolve to the assets directory')
    versions = {'python': sys.version, 'jobs': JOBS}
    for program in ('xelatex', 'pdflatex', 'pandoc', 'pdffonts'):
        option = '-v' if program == 'pdffonts' else '--version'
        output = subprocess.run([program, option], cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True).stdout
        versions[program] = output.strip()
        print(output.splitlines()[0], flush=True)
    (ROOT / 'reports/BUILD_ENVIRONMENT_18.json').write_text(json.dumps(versions, indent=2) + '\n', encoding='utf-8')


def prepare():
    for name in ('TOO_taijitu_upright_11', 'TOO_taijitu_construction_plate_11'):
        invoke(['xelatex', '-interaction=nonstopmode', '-halt-on-error', name + '.tex'], 'asset_' + name, ROOT / 'assets')
    invoke([PYTHON, 'build_covers_15.py'], 'covers')
    invoke([PYTHON, 'figures/rebuild_all_figures.py', '--jobs', str(JOBS)], 'figure_source_build')
    invoke([PYTHON, 'figures/rebuild_public_08.py'], 'figure_public_build')
    invoke([PYTHON, 'figures/audit_labels_08.py'], 'figure_label_audit')
    regenerate('prepare')


def regenerate(label):
    invoke([PYTHON, 'TOO_retypeset_pipeline_15.py'], f'pipeline_{label}')
    invoke([PYTHON, 'generate_machine_exports_15.py'], f'exports_{label}')


def build_pdf(name, phase, clean=False):
    if clean:
        for suffix in ('.aux', '.toc', '.out', '.log', '.pdf', '.lof', '.lot', '.xdv', '.synctex.gz'):
            (BUILD / (name + suffix)).unlink(missing_ok=True)
    markdown = f'build/{name}.md'
    extra = []
    if name == 'Complete_Master':
        markdown = 'build/Complete_Master_math.md'
        extra = ['--template=too_latex_template.tex']
    command = [
        'pandoc', markdown, '-f', 'markdown+raw_tex+tex_math_single_backslash+autolink_bare_uris',
        '-t', 'latex', '-s', '--number-sections', *extra,
        '-V', 'documentclass=book', '-V', 'classoption=twoside,openany', '-V', 'fontsize=11pt',
        '-V', 'geometry:paperwidth=8.5in', '-V', 'geometry:paperheight=11in',
        '-V', 'geometry:inner=1.20in', '-V', 'geometry:outer=0.88in',
        '-V', 'geometry:top=0.95in', '-V', 'geometry:bottom=0.94in',
        '--include-in-header=build/header.tex', '-o', f'build/{name}.tex',
    ]
    invoke(command, f'{name}_{phase}_pandoc')
    invoke([PYTHON, 'typeset_adjustments_15.py', f'build/{name}.tex'], f'{name}_{phase}_adjustments')
    final_console = None
    for pass_number in range(1, 4):
        final_console = invoke(
            ['xelatex', '-interaction=nonstopmode', '-halt-on-error', name + '.tex'],
            f'{name}_{phase}_pass{pass_number}', BUILD,
        )
    with fitz.open(BUILD / (name + '.pdf')) as document:
        page_count = len(document)
    print(f'BUILT {name} {phase}: {page_count} pages, three XeLaTeX passes', flush=True)
    return {'name': name, 'phase': phase, 'pages': page_count, 'console': str(final_console.relative_to(ROOT))}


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
        shutil.copy2(BUILD / (name + '.pdf'), ROOT / f'pdf/AMTO_Revision_18_{label}.pdf')
        shutil.copy2(BUILD / (name + '.log'), LOGS / f'{name}_xelatex.log')
        shutil.copy2(ROOT / results[name]['console'], LOGS / f'{name}_console.log')
        cover = ROOT / f'covers/{label}_Front_Cover_15.pdf'
        if not cover.is_file():
            raise RuntimeError(f'Cover was not built: {cover.relative_to(ROOT)}')
        shutil.copy2(cover, ROOT / f'pdf/AMTO_Revision_18_{label}_Front_Cover.pdf')


def typeset():
    result = batched(NAMES, 'initial', clean=True)
    overlay_iterations = 0
    for overlay_iterations in range(1, 4):
        invoke([PYTHON, 'synchronize_atlas_pages_18.py'], f'atlas_sync_{overlay_iterations}')
        before = read_plate_pages(BUILD / 'Complete_Master.pdf')[1]
        unaffected = {name: (BUILD / f'{name}.md').read_bytes() for name in ('Volume_I', 'Volume_II')}
        regenerate(f'overlay_{overlay_iterations}')
        names = ['Volume_III', 'Complete_Master']
        names.extend(name for name, content in unaffected.items() if content != (BUILD / f'{name}.md').read_bytes())
        result.update(batched(names, f'overlay_{overlay_iterations}'))
        after = read_plate_pages(BUILD / 'Complete_Master.pdf')[1]
        if before == after:
            print(f'ATLAS OVERLAY STABLE after {overlay_iterations} rebuild(s)', flush=True)
            break
        print('ATLAS LOCATORS MOVED; rebuilding from the new physical pages', flush=True)
    else:
        raise RuntimeError('Atlas page overlay did not converge after three rebuilds')
    publish_outputs(result)
    report = {'revision': 18, 'master_sha256': MASTER_SHA, 'overlay_iterations': overlay_iterations, 'editions': result}
    (ROOT / 'reports/BUILD_RESULT_18.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    invoke([PYTHON, 'qc_revision_18.py'], 'qc_revision_18')
    print((LOGS / 'qc_revision_18.console.log').read_text(encoding='utf-8'), end='', flush=True)
    gap_log = invoke([PYTHON, 'tools/anchorgap.py', 'build/Complete_Master.aux', 'build/Complete_Master.pdf'], 'anchor_gap_18')
    shutil.copy2(gap_log, ROOT / 'reports/ANCHOR_GAPS_18.txt')
    print(gap_log.read_text(encoding='utf-8'), end='', flush=True)
    if hashlib.sha256(MASTER.read_bytes()).hexdigest() != MASTER_SHA:
        raise RuntimeError('Master 18 changed during the build')
    invoke([PYTHON, 'tools/verify_reference_placement_18.py', '--require-match'], 'reference_placement_18')
    print((LOGS / 'reference_placement_18.console.log').read_text(encoding='utf-8'), end='', flush=True)
    print('All four editions, four covers, exports, atlas locators, and final logs verified.', flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=('all', 'prepare', 'typeset'), default='all', nargs='?')
    arguments = parser.parse_args()
    initialize()
    if arguments.mode in ('all', 'prepare'):
        prepare()
    if arguments.mode in ('all', 'typeset'):
        typeset()


if __name__ == '__main__':
    main()
