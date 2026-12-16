#!/usr/bin/env python3
"""Apply the declared Revision 20 layout annotations to one generated TeX file.

Usage: python3 postprocess_layout_20.py build/Complete_Master.tex
The supplied master is never opened for writing.
"""
from pathlib import Path
import collections
import hashlib
import json
import os
import re
import sys


def transform(text):
    counts = collections.Counter()
    # The four introductory paragraphs describe their diagrams directly. Keep
    # each complete paragraph with its vector drawing, so neither a normal
    # page break nor a queued plate can intervene. Parsing the already-rendered
    # TeX preserves Pandoc's treatment of all inline mathematics in the prose.
    diagram_pattern = r'\\TOOInlineDiagramBegin\{([0-9]+\.[0-9]+)\}\s*(.*?)\s*\\TOOInlineDiagramEnd\{\}'
    for marker in reversed(list(re.finditer(diagram_pattern, text, re.S))):
        section, drawing = marker.groups()
        if drawing.count(r'\begin{tikzpicture}') != 1 or drawing.count(r'\end{tikzpicture}') != 1:
            raise ValueError(('Inline-diagram annotation must contain one drawing', section))
        prior_end = marker.start()
        while prior_end and text[prior_end - 1].isspace():
            prior_end -= 1
        prior_start = text.rfind('\n\n', 0, prior_end) + 2
        paragraph = text[prior_start:prior_end].strip()
        if not paragraph or not paragraph.endswith(':') or any(token in paragraph for token in
                (r'\begin{', r'\section', r'\TOO', r'\% Source:')):
            raise ValueError(('Unexpected inline-diagram introductory paragraph', section, paragraph))
        label = 'too:inline-' + section
        replacement = '\n'.join([r'\begin{TOOinlinediagram}', r'\label{' + label + ':start}',
                                 paragraph, '', drawing.strip(), r'\label{' + label + ':end}',
                                 r'\end{TOOinlinediagram}'])
        text = text[:prior_start] + replacement + text[marker.end():]
        counts['inline_diagram_introductions_kept'] += 1
    def short_table(match):
        rows = int(match.group(1))
        if rows > 6:
            raise ValueError(('Short-table marker has more than six body rows', rows))
        table = match.group(2).strip()
        if table.count(r'\begin{longtable}') != 1 or table.count(r'\end{longtable}') != 1:
            raise ValueError('Short-table annotation must surround exactly one longtable')
        if not table.startswith(r'\begin{longtable}') or not table.endswith(r'\end{longtable}'):
            raise ValueError('Unexpected content inside a short-table annotation')
        before, after = table.split(r'\endhead', 1)
        if r'\endfirsthead' in before:
            before = before.split(r'\endfirsthead', 1)[0]
        footer, body = after.split(r'\endlastfoot', 1)
        if r'\endfoot' in footer:
            footer = footer.split(r'\endfoot', 1)[1]
        before = re.sub(r'\\begin\{longtable\}(?:\[[^\]]*\])?', lambda _: r'\begin{tabular}', before, count=1)
        # This six-row bibliographical table contains much more prose in its
        # middle column and very short return routes in the last. Give its
        # actual content the width it needs before any height-fit safeguard.
        if all(label in before for label in ('Subject and witness', 'Reading retained here', 'Return route')):
            weights = iter(('0.32', '0.52', '0.16'))
            before, changed = re.subn(r'\\real\{0\.3333\}', lambda _: r'\real{' + next(weights) + '}', before)
            if changed != 3:
                raise ValueError('Unexpected column layout in the J.3 witness table')
            counts['witness_table_column_widths'] += 1
        body = body.removesuffix(r'\end{longtable}').rstrip()
        counts['short_tables_boxed'] += 1
        label = f'too:shorttable-{counts["short_tables_boxed"]:03d}'
        result = '\n'.join([r'\begin{TOOshorttable}', r'\label{' + label + ':start}', before.rstrip(), body, footer.strip(), r'\end{tabular}', r'\label{' + label + ':end}', r'\end{TOOshorttable}'])
        return result
    text = re.sub(r'\\TOOShortTableBegin\{(\d+)\}\s*(.*?)\s*\\TOOShortTableEnd\{\}', short_table, text, flags=re.S)
    # longtable inserts its own breakable start penalty, so an external
    # \nobreak cannot retain its lead-in. Place the lead-in in the FIRST head
    # only: longtable then measures the paragraph, header, and first body row
    # together before choosing a page. Its repeated header remains unchanged.
    for marker in reversed(list(re.finditer(r'\\TOOtablelead\{\}', text))):
        following = re.match(r'\s*(\\begin\{longtable\}.*?\\end\{longtable\})', text[marker.end():], re.S)
        if following is None:
            continue
        prior_end = marker.start()
        while prior_end and text[prior_end - 1].isspace():
            prior_end -= 1
        prior_start = text.rfind('\n\n', 0, prior_end) + 2
        paragraph = text[prior_start:prior_end].strip()
        if not paragraph or r'\begin{' in paragraph or r'\section' in paragraph:
            raise ValueError('Unexpected long-table lead-in paragraph')
        table = following.group(1)
        prefix, rest = table.split(r'\toprule\noalign{}', 1)
        heading, remainder = rest.split(r'\endhead', 1)
        if r'\endfirsthead' in heading:
            raise ValueError('Unexpected existing first head in a marked long table')
        columns = len(re.findall(r'(?<!\\)&', heading.split(r'\midrule', 1)[0])) + 1
        if not 1 <= columns <= 12:
            raise ValueError(('Invalid long-table column count', columns))
        first_paragraph = (r'\multicolumn{' + str(columns) + r'}{@{}p{\textwidth}@{}}{\normalfont\normalsize '
                           + paragraph + r'\par\vspace{6pt}} \\*' + '\n')
        header = r'\toprule\noalign{}' + heading
        table = prefix + first_paragraph + header + r'\endfirsthead' + '\n' + header + r'\endhead' + remainder
        stop = marker.end() + following.end()
        text = text[:prior_start] + table + text[stop:]
        counts['long_table_leadins_in_first_head'] += 1
        counts['table_leadins_kept'] += 1
    def join_before(match):
        counts['display_leadins_joined'] += 1
        return '\n' + match.group(1)
    text = re.sub(r'\s*\\TOOjoinbefore\{\}\s*(\\\[)', join_before, text)
    def join_after(match):
        counts['display_continuations_joined'] += 1
        return match.group(1) + '\n'
    text = re.sub(r'(\\\])\s*\\TOOjoinafter\{\}\s*', join_after, text)
    # Six short runs in this source contain two or three consecutive displays.
    # Keep each run as one block; no equations are combined or rewritten.
    def display_group(match):
        counts['consecutive_display_groups_kept'] += 1
        return '\n' + r'\begin{TOOdisplaygroup}' + '\n' + match.group(0) + '\n' + r'\end{TOOdisplaygroup}' + '\n'
    text = re.sub(r'\\\[(?:(?!\\\]).)*\\\](?:\s*\\\[(?:(?!\\\]).)*\\\])+', display_group, text, flags=re.S)
    def table_lead(match):
        counts['table_leadins_kept'] += 1
        return '\n' + r'\par\nobreak' + '\n'
    text = re.sub(r'\s*\\TOOtablelead\{\}\s*', table_lead, text)
    def url_line(match):
        counts['standalone_url_lines'] += 1
        return '\n'.join([r'\par\noindent\begingroup\raggedright', r'\url{' + match.group(1) + '}', r'\par\endgroup'])
    text = re.sub(r'\\TOOurl\{([^}]+)\}', url_line, text)
    # Unusually long unbroken URL paths still need to fit when breaks are
    # limited to slashes. Reduce only those URLs; characters and hyperlink
    # destinations remain unchanged.
    def long_url(match):
        url = match.group(1)
        longest = max(map(len, url.split('/')))
        if longest <= 55:
            return match.group(0)
        size = 'scriptsize' if longest > 90 else 'footnotesize'
        counts['long_url_path_' + size] += 1
        return '{\\' + size + r'\url{' + url + '}}'
    text = re.sub(r'\\url\{([^}]+)\}', long_url, text)
    # Revision 20: retain the paragraph indent while allowing note lines to end
    # naturally. Global Urlmuskip=0mu also covers addresses outside numbered notes.
    def ragged_note(match):
        counts['source_notes_with_url_ragged_right'] += 1
        return r'\begingroup\rightskip=0pt plus 1fil\relax' + '\n' + match.group(1) + r'\par\endgroup' + '\n\n'
    text = re.sub(r'(?m)^(\{\[\}\d+\{\]\}(?:(?!\n\n).)*?\\url\{(?:(?!\n\n).)*?)\n\n', ragged_note, text, flags=re.S)
    leftovers = re.findall(r'\\TOO(?:ShortTableBegin|ShortTableEnd|joinbefore|joinafter|tablelead|url)\b', text)
    # A macro definition in the header is harmless; actual pending annotations
    # always have an immediate argument, and must all have been consumed.
    if re.search(r'\\TOO(?:ShortTableBegin|ShortTableEnd|InlineDiagramBegin|InlineDiagramEnd|joinbefore|joinafter|tablelead)\{', text):
        raise ValueError('An unprocessed layout annotation remains in generated TeX')
    if re.search(r'\\%\s*Source:\s*Master\s*(?:19|20)\b', text):
        raise ValueError('Inline diagram provenance was escaped into visible TeX prose')
    if r'\enlargethispage' in text:
        raise ValueError('Revision 20 generated TeX still contains a local page expansion')
    return text, dict(counts)


def main():
    if len(sys.argv) != 2:
        raise SystemExit('Usage: postprocess_layout_20.py GENERATED.tex')
    path = Path(sys.argv[1]).resolve()
    original = path.read_text(encoding='utf-8')
    output, counts = transform(original)
    path.write_text(output, encoding='utf-8')
    report = {'revision': 20, 'tex_file': path.name, 'counts': counts,
              'input_sha256': hashlib.sha256(original.encode()).hexdigest(),
              'output_sha256': hashlib.sha256(output.encode()).hexdigest()}
    path.with_name(path.stem + '_layout_tex_20.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(path.name, 'Revision 20 layout:', json.dumps(counts, sort_keys=True))


if __name__ == '__main__':
    main()
