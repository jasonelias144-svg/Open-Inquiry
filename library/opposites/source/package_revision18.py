#!/usr/bin/env python3
"""Create the two bounded Revision 18 handoff ZIPs and their shared manifest."""
from pathlib import Path
import argparse
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parent
MANIFEST = 'SHA256SUMS_REVISION_18.txt'
SHARED = ('README_REVISION_18.md', 'CLAUDE_HANDOFF_REVISION_18.md')
LIMIT = 30_000_000


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def select_source():
    paths = set()
    for p in ROOT.iterdir():
        if p.is_file() and (p.suffix in {'.py', '.sh', '.tex'} or p.name in {
            'LICENSE', 'machine_note_template_15.md', 'CHANGES_18.tsv',
            'REVIEW_NOTES_18.txt', 'PLATE_PAGES_18_TL2023.tsv', *SHARED,
        }):
            paths.add(p)
    for directory in ('source', 'patches', 'claude_tools_15', 'claude_tools_16',
                      'claude_tools_17', 'claude_tools_18', 'lean', 'atlas',
                      'tools', 'tests', 'input'):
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
    for p in (ROOT / 'build').iterdir():
        if p.is_file() and p.suffix in {'.md', '.tex', '.aux', '.toc', '.json'}:
            paths.add(p)
    paths.add(ROOT / 'text/A_Mathematical_Theory_of_Opposites_18.md')
    for p in (ROOT / 'reports').rglob('*'):
        rel = p.relative_to(ROOT / 'reports')
        if p.is_file() and '__pycache__' not in rel.parts and p.suffix != '.pyc' and '18' in str(rel):
            paths.add(p)
    log_names = {f'{name}_{kind}.log' for name in
                 ('Complete_Master', 'Volume_I', 'Volume_II', 'Volume_III')
                 for kind in ('xelatex', 'console')}
    for p in (ROOT / 'logs').iterdir():
        if p.is_file() and (p.name in log_names or p.name.endswith('.console.log')):
            paths.add(p)
    full = ROOT / 'logs/full_build_console.log'
    if full.is_file() and full.read_text(errors='replace').startswith('REVISION 18 all BUILD STARTED'):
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
        if not console.rstrip().endswith('REVISION 18 all BUILD COMPLETED SUCCESSFULLY'):
            raise ValueError('Final packaging requires a successful complete clean-build console')
        if not json.loads((ROOT / 'reports/QC_REVISION_18.json').read_text())['pass']:
            raise ValueError('Final packaging requires successful current QC')
    source_paths = select_source()
    pdf_paths = {ROOT / f'pdf/AMTO_Revision_18_{name}{suffix}.pdf'
                 for name in ('Complete', 'Volume_I', 'Volume_II', 'Volume_III')
                 for suffix in ('', '_Front_Cover')}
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
    source_zip = destination / 'AMTO_Revision_18_Source_Package.zip'
    pdf_zip = destination / 'AMTO_Revision_18_PDF_Package.zip'
    make_zip(source_zip, source_paths)
    make_zip(pdf_zip, pdf_paths)
    info = {'manifest_entries': len(lines), 'source_entries': len(source_paths),
            'pdf_entries': len(pdf_paths), 'archives': []}
    for path in (source_zip, pdf_zip):
        info['archives'].append({'file_name': path.name, 'bytes': path.stat().st_size,
                                 'sha256': digest(path)})
    (destination / 'ARCHIVE_INFO_18.json').write_text(json.dumps(info, indent=2) + '\n')
    print(json.dumps(info, indent=2))


if __name__ == '__main__':
    main()
