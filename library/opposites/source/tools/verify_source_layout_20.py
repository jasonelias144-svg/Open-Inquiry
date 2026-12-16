#!/usr/bin/env python3
"""Check declared R20 source-layout structures in the generated complete TeX.

This is a structural check. Compiled section placement and single-page tables
are verified separately from AUX files; visual PDF scans remain necessary.
"""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--build-dir', default=os.environ.get('AMTO_BUILD_DIR', 'build'))
    parser.add_argument('--master', default=os.environ.get('AMTO_MASTER', 'source/A_Mathematical_Theory_of_Opposites_Master_20.txt'))
    parser.add_argument('--require-match', action='store_true')
    args = parser.parse_args()
    build = ROOT / args.build_dir
    master_path = ROOT / args.master
    master_bytes = master_path.read_bytes()
    master = master_bytes.decode('utf-8')
    master_sha = hashlib.sha256(master_bytes).hexdigest()
    tex_path = build / 'Complete_Master.tex'
    tex = tex_path.read_text(encoding='utf-8')
    preamble, body = tex.split(r'\begin{document}', 1)
    checks = []

    def check(name, actual, expected):
        checks.append({'check': name, 'actual': actual, 'expected': expected, 'pass': actual == expected})

    check('document_class_is_book', bool(re.search(r'\\documentclass\[[\s\S]*?\]\{book\}', preamble)), True)
    check('master_hash_in_machine_note', master_sha in body, True)
    check('selected_master_filename_in_machine_note', master_path.name.replace('_', r'\_') in body, True)
    if os.environ.get('AMTO_MASTER_SHA256'):
        check('selected_master_digest_matches_environment', master_sha, os.environ['AMTO_MASTER_SHA256'])
    check('twelve_part_openers', body.count(r'\TOOpartbegin{'), 12)
    check('one_reference_appendix_opener', len(re.findall(r'^\\TOOappendixbegin\s*$', body, re.M)), 1)
    check('no_stray_uppercase_part_lines', len(re.findall(r'^PART [IVX]+(?:\s+—|\s*$)', body, re.M)), 0)
    check('four_drawn_inline_diagrams', body.count(r'\begin{tikzpicture}'), 4)
    check('four_diagram_introductions_kept_with_drawings', body.count(r'\begin{TOOinlinediagram}'), 4)
    check('no_visible_diagram_source_provenance', bool(re.search(r'\\%\s*Source:\s*Master\s*(?:19|20)\b', body)), False)
    check('four_diagram_boundary_pairs', sorted(re.findall(r'\\label\{too:inline-([0-9]+\.[0-9]+):(start|end)\}', body)),
          sorted((section, boundary) for section in ('32.5', '36.2', '67.4', '93.8') for boundary in ('start', 'end')))
    check('no_rendered_mermaid_source', 'flowchart TD' in body or '```mermaid' in body, False)
    check('source_note_headings_unnumbered', len(re.findall(r'\\subsection\*\{Source notes?\}', body)), 93)
    check('source_note_continuation_headings', body.count(r'\subsection*{Source note continuation}'), 3)
    wanted_titles = re.findall(r'^[A-M0-9]+\.[0-9]+\.[0-9]+ (.+)$', master, re.M)
    found_titles = [re.sub(r'\s+', ' ', value) for value in re.findall(r'\\subsection\{([^}]+)\}', body)]
    check('seven_three_level_headings', found_titles, wanted_titles)
    check('no_local_page_expansions', r'\enlargethispage' in tex, False)
    check('ragged_bottom_deliberately_enabled', r'\raggedbottom' in preamble, True)
    check('no_flushbottom_override', r'\flushbottom' in preamble, False)
    for penalty in ('widowpenalty', 'clubpenalty', 'brokenpenalty', 'displaywidowpenalty', 'predisplaypenalty'):
        check(penalty + '_10000_in_book_preamble', '\\' + penalty + '=10000' in preamble, True)
    check('even_running_head_only_at_outer_edge', r'\fancyhead[LE]{\small\sffamily A MATHEMATICAL THEORY OF OPPOSITES}' in preamble, True)
    check('odd_running_head_only_at_outer_edge', r'\fancyhead[RO]{\small\sffamily\nouppercase{\leftmark}}' in preamble, True)
    check('short_tables_boxed', body.count(r'\begin{TOOshorttable}'), 301)
    check('long_tables_retained', body.count(r'\begin{longtable}'), 50)
    check('short_table_boundary_labels', len(re.findall(r'\\label\{too:shorttable-\d+:(?:start|end)\}', body)), 602)
    check('long_table_leadins_in_first_head', body.count(r'\endfirsthead'), 17)
    check('consecutive_display_groups', body.count(r'\begin{TOOdisplaygroup}'), 6)
    check('standalone_url_lines_preserved', body.count(r'\par\noindent\begingroup\raggedright'), 27)
    check('unprocessed_layout_markers', len(re.findall(r'\\TOO(?:ShortTableBegin|ShortTableEnd|InlineDiagramBegin|InlineDiagramEnd|joinbefore|joinafter|tablelead|url)\{', body)), 0)
    for chapter in (64, 65, 66, 67, 68, 69, 70, 71, 72, 74, 75):
        opening = r'\setcounter{chapter}{' + str(chapter - 1) + '}'
        following = r'\setcounter{chapter}{' + str(chapter) + '}'
        chunk = body.split(opening, 1)[1].split(following, 1)[0]
        heading = chunk.find(r'\subsection*{Source notes}')
        first_reference = re.search(r'(?m)^\{\[\}\d+\{\]\}', chunk)
        check(f'chapter_{chapter}_references_have_source_heading', heading >= 0 and first_reference is not None and heading < first_reference.start(), True)
    report = {'revision': 20,
              'scope': 'Generated source structure only; compiled AUX checks and visual PDF scans are separate',
              'master_file': master_path.name, 'master_sha256': master_sha,
              'tex_sha256': hashlib.sha256(tex_path.read_bytes()).hexdigest(),
              'checks': checks, 'pass': all(item['pass'] for item in checks)}
    (build / 'SOURCE_LAYOUT_CHECK_20.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    failures = [item['check'] for item in checks if not item['pass']]
    print(f'Source layout: {len(checks) - len(failures)}/{len(checks)} checks pass; failures: {failures}')
    if args.require_match and failures:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
