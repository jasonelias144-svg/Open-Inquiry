"""Source-preserving Revision 20 layout transforms used only by the PDF pipeline."""
from pathlib import Path
import collections
import csv
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent
ROMANS = ('I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII')
MISSING_SOURCE_HEADINGS = {64, 65, 66, 67, 68, 69, 70, 71, 72, 74, 75}


def read_figure_sections():
    lines = (ROOT / 'FIGURE_SECTIONS_20.tsv').read_text(encoding='utf-8').splitlines()
    rows = list(csv.DictReader((line for line in lines if not line.startswith('#')), delimiter='\t'))
    result = {int(row['figure']): row for row in rows}
    if len(rows) != 116 or set(result) != set(range(1, 117)):
        raise ValueError('FIGURE_SECTIONS_20.tsv must specify all 116 figures exactly once')
    for row in result.values():
        row['section'] = int(row['section'])
    return result


def reading_order():
    with (ROOT / 'figures/reading_order_concordance_08.csv').open(newline='', encoding='utf-8') as handle:
        rows = list(csv.DictReader(handle))
    result = {int(row['stable_source_id']): int(row['reader_figure']) for row in rows}
    if len(result) != 116 or set(result.values()) != set(range(1, 117)):
        raise ValueError('Figure concordance must map 116 stable IDs to reading numbers')
    return result


def separate_frontmatter(text):
    """Move already-written part/appendix introductions out of preceding chunks."""
    introductions = {}
    removals = []
    for match in re.finditer(r'^PART ([IVXLCDM]+)(?:[ \t]+—[^\n]*)?[ \t]*\n', text, re.M):
        roman = match.group(1)
        if roman not in ROMANS:
            raise ValueError(('Unexpected part number', roman))
        following = re.search(r'^CHAPTER \d+\s*$', text[match.end():], re.M)
        if not following:
            raise ValueError(('Part has no following chapter', roman))
        stop = match.end() + following.start()
        body = text[match.end():stop].strip()
        if roman == 'XII' and body.startswith('A LIVING METHOD OF INQUIRY\n'):
            body = body.split('\n', 1)[1].strip()
        number = ROMANS.index(roman) + 1
        if number in introductions:
            raise ValueError(('Duplicate part opener', number))
        introductions[number] = body
        removals.append((match.start(), stop))
    if set(introductions) != set(range(1, 13)):
        raise ValueError('Expected exactly twelve part heading blocks')
    marker = re.search(r'^REFERENCE APPENDICES[ \t]*\n', text, re.M)
    if not marker:
        raise ValueError('Reference appendices opener is missing')
    first_appendix = re.search(r'^APPENDIX A\s*$', text[marker.end():], re.M)
    if not first_appendix:
        raise ValueError('Reference opener is not followed by Appendix A')
    stop = marker.end() + first_appendix.start()
    appendix_intro = text[marker.end():stop].strip()
    if not appendix_intro.startswith('HOW TO USE THESE APPENDICES\n'):
        raise ValueError('Unexpected reference appendices introductory heading')
    appendix_intro = appendix_intro.split('\n', 1)[1].strip()
    removals.append((marker.start(), stop))
    cleaned = text
    for start, stop in sorted(removals, reverse=True):
        cleaned = cleaned[:start] + cleaned[stop:]
    return cleaned, introductions, appendix_intro


def tex_plain(text):
    replacements = {'&': r'\&', '%': r'\%', '_': r'\_', '#': r'\#', '$': r'\$'}
    return ''.join(replacements.get(character, character) for character in text)


def part_page(number, title, introduction):
    return '\n'.join(['', r'\TOOpartbegin{' + tex_plain(title) + '}', '', introduction, '', r'\TOOfrontend', ''])


def appendix_page(introduction):
    return '\n'.join(['', r'\TOOappendixbegin', '', r'\subsection*{How to use these appendices}', '', introduction, '', r'\TOOfrontend', ''])


def render_preface(intro):
    out = []
    for line in intro.splitlines():
        stripped = line.strip()
        if stripped == 'INTRODUCTION':
            out.extend(['', r'\chapter*{Introduction}', r'\addcontentsline{toc}{chapter}{Introduction}', r'\markboth{Introduction}{Introduction}', ''])
        elif re.match(r'^Part [IVXLCDM]+\s+—\s+', stripped) or stripped == 'Reference Appendices A–M':
            out.extend(['', r'\subsection*{' + tex_plain(stripped) + '}', ''])
        elif re.match(r'^Chapters \d+–\d+$', stripped):
            out.extend([r'\noindent\textit{' + tex_plain(stripped) + r'}\par', ''])
        else:
            out.append(line)
    return '\n'.join(out)


def source_heading(line):
    stripped = line.strip()
    if re.fullmatch(r'Source notes?', stripped, re.I):
        plural = stripped.lower().endswith('notes')
        return [' ', r'\subsection*{Source notes}' if plural else r'\subsection*{Source note}', '']
    if stripped.startswith('Source note continuation:'):
        remainder = stripped.removeprefix('Source note continuation:').lstrip()
        return ['', r'\subsection*{Source note continuation}', '', remainder, '']
    return None


def _prior_text(lines):
    return next((line.strip() for line in reversed(lines) if line.strip()), '')


def _prose(line):
    # An inline mathematical subject is still prose: ``\(T\) has order ...``.
    return bool(line) and (line.startswith(r'\(') or not line.startswith(('#', '|', '\\', '%', '<!--', '```')))


def _sentence_end(line):
    # End-of-sentence citation markers remain part of the same sentence.
    line = re.sub(r'(?:\[[A-Za-z0-9,; .–-]+\])+$', '', line).rstrip()
    return bool(re.search(r'[.?!][”’"\']?$', line))


def format_markdown(markdown, name, build_dir):
    """Annotate tables/displays for the generated-TeX pass and embed four drawings."""
    stats = collections.Counter()
    diagram_files = {32: 'inline_32_19.tex', 36: 'inline_36_19.tex', 67: 'inline_67_19.tex', 93: 'inline_93_19.tex'}
    diagram_sections = {32: '32.5', 36: '36.2', 67: '67.4', 93: '93.8'}
    diagram_patterns = [
        ('M["Mira"]', 32),
        ('w["Assembly w"]', 36),
        ('H["H"] --- A["A"]', 67),
        ('C["Carrier x(t)"]', 93),
    ]
    def draw(match):
        block = match.group(1)
        matches = [chapter for token, chapter in diagram_patterns if token in block]
        if len(matches) != 1:
            raise ValueError(('Unknown or ambiguous Mermaid source', block))
        chapter = matches[0]
        drawing = (ROOT / 'diagrams' / diagram_files[chapter]).read_text(encoding='utf-8')
        # File-level provenance belongs in the source, never in Pandoc prose.
        # A percent comment outside a raw TeX environment is escaped by Pandoc
        # and would otherwise become visible text in the finished book.
        drawing, removed = re.subn(r'(?m)^[ \t]*%[^\n]*(?:\n|$)', '', drawing)
        if drawing.count(r'\begin{tikzpicture}') != 1 or drawing.count(r'\end{tikzpicture}') != 1:
            raise ValueError(('Expected one inline vector drawing', chapter))
        stats['drawn_mermaid_blocks'] += 1
        stats['diagram_source_comments_excluded'] += removed
        return '\n\n' + r'\TOOInlineDiagramBegin{' + diagram_sections[chapter] + '}\n\n' + drawing.strip() + '\n\n' + r'\TOOInlineDiagramEnd{}' + '\n\n'
    markdown = re.sub(r'```mermaid\s*\n(.*?)```', draw, markdown, flags=re.S)
    lines = markdown.splitlines()
    out = []
    index = 0
    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        if re.fullmatch(r'https?://\S+', stripped):
            out.extend(['', r'\TOOurl{' + stripped + '}', ''])
            stats['standalone_url_lines'] += 1
            index += 1
            continue
        if stripped in (r'\[', '$$'):
            end_delimiter = r'\]' if stripped == r'\[' else '$$'
            stop = next((j for j in range(index + 1, len(lines)) if lines[j].strip() == end_delimiter), None)
            if stop is None:
                raise ValueError(('Unclosed display', name, index + 1))
            before = _prior_text(out)
            after_index = next((j for j in range(stop + 1, len(lines)) if lines[j].strip()), None)
            after = lines[after_index].lstrip() if after_index is not None else ''
            continuation = bool(re.match(r'[a-z]', after))
            join_before = _prose(before) and (not _sentence_end(before) or continuation)
            if join_before:
                out.extend(['', r'\TOOjoinbefore{}', ''])
                stats['display_leadins_joined'] += 1
            out.extend(lines[index:stop + 1])
            if continuation:
                out.extend(['', r'\TOOjoinafter{}', ''])
                stats['display_continuations_joined'] += 1
            index = stop + 1
            continue
        if stripped.startswith('|') and index + 1 < len(lines) and re.match(r'^\|\s*:?-{3}', lines[index + 1].strip()):
            stop = index + 2
            while stop < len(lines) and lines[stop].lstrip().startswith('|'):
                stop += 1
            body_rows = stop - index - 2
            before = _prior_text(out)
            if _prose(before) and not _sentence_end(before):
                out.extend(['', r'\TOOtablelead{}', ''])
                stats['table_leadins_kept'] += 1
            if body_rows <= 6:
                out.extend(['', r'\TOOShortTableBegin{' + str(body_rows) + '}', ''])
                stats['short_tables_boxed'] += 1
            else:
                stats['long_tables_retained'] += 1
            out.extend(lines[index:stop])
            if body_rows <= 6:
                out.extend(['', r'\TOOShortTableEnd{}', ''])
            index = stop
            continue
        out.append(line)
        index += 1
    result = '\n'.join(out) + '\n'
    if '```mermaid' in result:
        raise AssertionError('A Mermaid block remains in generated PDF input')
    report = {'revision': 20, 'edition': name, 'counts': dict(stats), 'generated_markdown_sha256': hashlib.sha256(result.encode()).hexdigest()}
    (Path(build_dir) / f'{name}_layout_source_20.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    return result
