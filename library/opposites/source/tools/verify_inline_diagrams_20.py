#!/usr/bin/env python3
"""Check compiled inline diagrams, introductory paragraphs, and provenance leaks.

The expected source-section IDs are fixed by the four diagrams in Master 20.
Generated boundary labels must be complete and unique, remain inside each
protected paragraph/drawing block, and resolve to one compiled page per block.
Actual PDF text is independently searched for leaked source-file provenance.
"""
from pathlib import Path
import argparse
import collections
import hashlib
import json
import os
import re
import unicodedata

import fitz
from verify_anchor_gaps_20 import balanced_group

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    'Volume_I': ('32.5', '36.2'),
    'Volume_II': ('67.4', '93.8'),
    'Volume_III': (),
    'Complete_Master': ('32.5', '36.2', '67.4', '93.8'),
}
LABEL = re.compile(r'\\label\{too:inline-([0-9]+\.[0-9]+):(start|end)\}')
AUX_LABEL = re.compile(r'\\newlabel\{too:inline-([0-9]+\.[0-9]+):(start|end)\}')
PROVENANCE = re.compile(r'\bSource\s*:\s*Master\s*(?:19|20)\b')


def tex_without_comments(text):
    """Discard TeX comments, retaining escaped percent signs that can print."""
    output = []
    for line in text.splitlines():
        stop = len(line)
        for position, char in enumerate(line):
            if char != '%':
                continue
            preceding = position - 1
            while preceding >= 0 and line[preceding] == '\\':
                preceding -= 1
            if (position - preceding - 1) % 2 == 0:
                stop = position
                break
        output.append(line[:stop])
    return '\n'.join(output)


def compiled_boundaries(text):
    records = []
    for match in AUX_LABEL.finditer(text):
        content, _ = balanced_group(text, match.end())
        fields, position = [], 0
        while position < len(content):
            if content[position].isspace():
                position += 1
                continue
            field, position = balanced_group(content, position)
            fields.append(field)
        if len(fields) < 2 or not fields[1].strip():
            raise ValueError(('Missing compiled page label for inline boundary', match.group(0)))
        records.append((match.group(1), match.group(2), fields[1]))
    return records


def inspect(build, edition):
    expected = EXPECTED[edition]
    paths = {kind: build / f'{edition}.{kind}' for kind in ('tex', 'aux', 'pdf')}
    tex = paths['tex'].read_text(encoding='utf-8')
    aux = paths['aux'].read_text(encoding='utf-8')
    wanted = {(section, boundary) for section in expected for boundary in ('start', 'end')}
    declarations = LABEL.findall(tex)
    declared_counts = collections.Counter(declarations)
    pages = {}
    compiled_counts = collections.Counter()
    for section, boundary, page in compiled_boundaries(aux):
        compiled_counts[(section, boundary)] += 1
        pages[(section, boundary)] = page
    duplicate_declarations = sorted([*key, count] for key, count in declared_counts.items() if count != 1)
    duplicate_compiled = sorted([*key, count] for key, count in compiled_counts.items() if count != 1)
    missing_declarations = sorted(wanted - set(declared_counts))
    extra_declarations = sorted(set(declared_counts) - wanted)
    missing_compiled = sorted(wanted - set(pages))
    extra_compiled = sorted(set(pages) - wanted)
    split = [{'section': section, 'start_page_label': pages.get((section, 'start')),
              'end_page_label': pages.get((section, 'end'))}
             for section in expected
             if pages.get((section, 'start')) != pages.get((section, 'end'))]

    protected = []
    malformed_blocks = []
    for block in re.findall(r'\\begin\{TOOinlinediagram\}(.*?)\\end\{TOOinlinediagram\}', tex, re.S):
        labels = LABEL.findall(block)
        if len(labels) != 2 or labels[0][1] != 'start' or labels[1] != (labels[0][0], 'end'):
            malformed_blocks.append({'labels': labels})
            continue
        section = labels[0][0]
        start = LABEL.search(block)
        drawing_start = block.find(r'\begin{center}')
        introduction = block[start.end():drawing_start].strip() if drawing_start > start.end() else ''
        if (not introduction.endswith(':') or not introduction
                or block.count(r'\begin{tikzpicture}') != 1
                or block.count(r'\end{tikzpicture}') != 1):
            malformed_blocks.append({'section': section, 'reason': 'Missing introductory paragraph or unique vector drawing'})
        protected.append(section)
    protected_inventory_matches = collections.Counter(protected) == collections.Counter(expected)
    escaped_provenance = bool(PROVENANCE.search(tex_without_comments(tex)))
    visible_provenance = []
    with fitz.open(paths['pdf']) as document:
        pdf_pages = len(document)
        for physical_page, page in enumerate(document, 1):
            text = unicodedata.normalize('NFKC', page.get_text())
            for match in PROVENANCE.finditer(text):
                visible_provenance.append({'physical_page': physical_page,
                                           'text': text[max(0, match.start() - 25):match.end() + 100].strip()})

    errors = (duplicate_declarations, duplicate_compiled, missing_declarations,
              extra_declarations, missing_compiled, extra_compiled, split,
              malformed_blocks, not protected_inventory_matches,
              escaped_provenance, visible_provenance)
    return {'edition': edition, 'expected_diagrams': list(expected),
            'compiled_boundary_count': len(pages),
            'missing_generated_labels': missing_declarations, 'extra_generated_labels': extra_declarations,
            'duplicate_generated_labels': duplicate_declarations,
            'missing_compiled_labels': missing_compiled, 'extra_compiled_labels': extra_compiled,
            'duplicate_compiled_labels': duplicate_compiled, 'split_diagrams': split,
            'protected_block_inventory_matches': protected_inventory_matches,
            'malformed_protected_blocks': malformed_blocks,
            'escaped_or_visible_tex_provenance': escaped_provenance,
            'visible_pdf_provenance': visible_provenance,
            'compiled_page_labels': {section: {'start': pages.get((section, 'start')),
                                              'end': pages.get((section, 'end'))} for section in expected},
            'pdf_pages': pdf_pages,
            **{kind + '_sha256': hashlib.sha256(path.read_bytes()).hexdigest() for kind, path in paths.items()},
            'pass': not any(errors)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build-dir', default=os.environ.get('AMTO_BUILD_DIR', 'build'))
    parser.add_argument('--editions', choices=tuple(EXPECTED), nargs='+', default=list(EXPECTED))
    parser.add_argument('--report', type=Path, help='Optional report path, e.g. to inspect preserved failed evidence without writing into it')
    parser.add_argument('--require-match', action='store_true')
    args = parser.parse_args()
    build = ROOT / args.build_dir
    results = [inspect(build, edition) for edition in args.editions]
    report = {'revision': 20,
              'method': 'Fixed section IDs by edition; generated and balanced-AUX boundary inventories; protected introductory paragraphs and drawings; compiled start/end page equality; actual PDF provenance search',
              'editions': results, 'pass': all(result['pass'] for result in results)}
    destination = args.report if args.report is not None else build / 'INLINE_DIAGRAM_CHECK_20.json'
    destination.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    for result in results:
        status = 'PASS' if result['pass'] else 'FAIL'
        print(f'{result["edition"]}: {len(result["expected_diagrams"])} expected inline diagrams, '
              f'{result["compiled_boundary_count"]} compiled boundaries, '
              f'{len(result["split_diagrams"])} split blocks, '
              f'{len(result["visible_pdf_provenance"])} visible provenance occurrences; {status}')
    if args.require_match and not report['pass']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
