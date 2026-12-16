#!/usr/bin/env python3
"""Create the two bounded Revision 19 handoff ZIPs and their shared manifest."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import zipfile

ROOT = Path(__file__).resolve().parent
MANIFEST = 'SHA256SUMS_REVISION_19.txt'
SHARED = ('README_REVISION_19.md', 'CLAUDE_HANDOFF_REVISION_19.md',
          'PRODUCTION_REVIEW_19.md')
LIMIT = 30_000_000


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def select_source():
    paths = set()
    for p in ROOT.iterdir():
        if p.is_file() and (p.suffix in {'.py', '.sh', '.tex'} or p.name in {
            'LICENSE', 'machine_note_template_15.md', 'CHANGES_19.tsv',
            '2026-11-20-1-for-chatgpt.txt', 'READ_LOG_19.tsv', 'EDIT_LOG_19.tsv',
            'FIGURE_SECTIONS_19.tsv', 'PLACEMENT_NOTES_19.tsv', 'URLCHECK_19.tsv',
            'machine_note_template_19.md', 'pm_pages.tsv', 'nm_pages.tsv', *SHARED,
        }):
            paths.add(p)
    for directory in ('source', 'patches', 'claude_tools_15', 'claude_tools_16',
                      'claude_tools_17', 'claude_tools_18', 'claude_tools_19', 'lean', 'atlas',
                      'tools', 'tests', 'input', 'diagrams', 'diagrams_19', 'scans'):
        base = ROOT / directory
        if base.exists():
            paths.update(p for p in base.rglob('*') if p.is_file()
                         and '__pycache__' not in p.parts and p.suffix != '.pyc')
    paths.update(p for p in (ROOT / 'assets').iterdir()
                 if p.is_file() and p.suffix in {'.pdf', '.tex'})
    for p in (ROOT / 'figures').rglob('*'):
        rel = p.relative_to(ROOT / 'figures')
        if not p.is_file() or p.is_symlink() or '__pycache__' in rel.parts:
            continue
        if len(rel.parts) == 1 and p.suffix in {'.py', '.tex', '.json', '.csv'}:
            paths.add(p)
        elif rel.parts[0] in {'groups', 'groups_print', 'style'} and p.suffix == '.tex':
            paths.add(p)
    # Generated Markdown/TeX/AUX files are recreated by the clean build. Keep
    # their compact audit reports rather than duplicate the entire master in
    # several generated forms inside the bounded source archive.
    for p in (ROOT / 'build').iterdir():
        if p.is_file() and p.suffix == '.json':
            paths.add(p)
    paths.add(ROOT / 'text/A_Mathematical_Theory_of_Opposites_19.md')
    for p in (ROOT / 'reports').rglob('*'):
        rel = p.relative_to(ROOT / 'reports')
        current = re.search(r'(?:^|[_-])19(?:[_.-]|$)', rel.parts[0])
        if rel.parts[0] == 'text_proof_visuals_19':
            continue  # superseded intermediate screenshots, not release evidence
        if rel.as_posix() == 'figure_review_19/All_116_Plates_19.pdf':
            continue  # carried in the companion PDF archive at this same path
        if p.is_file() and '__pycache__' not in rel.parts and p.suffix != '.pyc' and (current or p.name == 'FIGURE_PAGE_LOCATORS_18.json'):
            paths.add(p)
    log_names = {f'{name}_{kind}.log' for name in
                 ('Complete_Master', 'Volume_I', 'Volume_II', 'Volume_III')
                 for kind in ('xelatex', 'console')}
    for p in (ROOT / 'logs').iterdir():
        if p.is_file() and (p.name in log_names or p.name.endswith('.console.log')):
            paths.add(p)
    full = ROOT / 'logs/full_build_console.log'
    if full.is_file() and full.read_text(errors='replace').startswith('REVISION 19 all BUILD STARTED'):
        paths.add(full)
    return paths


def make_zip(path, paths):
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for p in sorted(paths):
            archive.write(p, p.relative_to(ROOT).as_posix())
    if path.stat().st_size >= LIMIT:
        raise ValueError(f'{path.name} exceeds the {LIMIT:,}-byte delivery limit')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--final', action='store_true')
    args = parser.parse_args()
    destination = args.output.resolve()
    destination.mkdir(parents=True, exist_ok=True)
    if args.final:
        console = (ROOT / 'logs/full_build_console.log').read_text()
        if not console.rstrip().endswith('REVISION 19 all BUILD COMPLETED SUCCESSFULLY'):
            raise ValueError('Final packaging requires a successful complete clean-build console')
        qc = json.loads((ROOT / 'reports/QC_REVISION_19.json').read_text())
        build = json.loads((ROOT / 'reports/BUILD_RESULT_19.json').read_text())
        if not qc['pass']:
            raise ValueError('Final packaging requires successful current QC')
        if not qc['final_master_mode'] or not build['final_master_mode']:
            raise ValueError('Final packaging requires the authorized Master 19 final')
        if digest(ROOT / qc['master_file']) != qc['master_sha256']:
            raise ValueError('The audited final master has changed')
        for name, item in qc['editions'].items():
            label = 'Complete' if name == 'Complete_Master' else name
            if digest(ROOT / f'pdf/AMTO_Revision_19_{label}.pdf') != item['pdf_sha256']:
                raise ValueError(f'The audited {label} PDF has changed')
        for name, item in qc['covers'].items():
            if digest(ROOT / f'pdf/AMTO_Revision_19_{name}_Front_Cover.pdf') != item['pdf_sha256']:
                raise ValueError(f'The audited {name} cover PDF has changed')
        visual = json.loads((ROOT / 'reports/FINAL_VISUAL_REVIEW_19.json').read_text())
        if not visual['pass']:
            raise ValueError('Final packaging requires completed final visual acceptance')
        for name, item in qc['editions'].items():
            if visual['edition_sha256'].get(name) != item['pdf_sha256']:
                raise ValueError(f'The visually reviewed {name} PDF has changed')
    source_paths = select_source()
    pdf_paths = {ROOT / f'pdf/AMTO_Revision_19_{name}{suffix}.pdf'
                 for name in ('Complete', 'Volume_I', 'Volume_II', 'Volume_III')
                 for suffix in ('', '_Front_Cover')}
    pdf_paths.add(ROOT / 'reports/figure_review_19/All_116_Plates_19.pdf')
    for name in SHARED:
        if (ROOT / name).is_file():
            source_paths.add(ROOT / name)
            pdf_paths.add(ROOT / name)
    union = source_paths | pdf_paths
    missing = [str(p.relative_to(ROOT)) for p in union if not p.is_file()]
    if missing:
        raise ValueError(f'Missing package inputs: {missing}')
    lines = [f'{digest(p)}  {p.relative_to(ROOT).as_posix()}' for p in sorted(union)]
    (ROOT / MANIFEST).write_text('\n'.join(lines) + '\n')
    source_paths.add(ROOT / MANIFEST)
    pdf_paths.add(ROOT / MANIFEST)
    source_zip = destination / 'AMTO_Revision_19_Source_Package.zip'
    pdf_zip = destination / 'AMTO_Revision_19_PDF_Package.zip'
    make_zip(source_zip, source_paths)
    make_zip(pdf_zip, pdf_paths)
    info = {'manifest_entries': len(lines), 'source_entries': len(source_paths),
            'pdf_entries': len(pdf_paths), 'archives': []}
    for path in (source_zip, pdf_zip):
        info['archives'].append({'file_name': path.name, 'bytes': path.stat().st_size,
                                 'sha256': digest(path)})
    (destination / 'ARCHIVE_INFO_19.json').write_text(json.dumps(info, indent=2) + '\n')
    print(json.dumps(info, indent=2))


if __name__ == '__main__':
    main()
