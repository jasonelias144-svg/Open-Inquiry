"""Write the atlas page numbers measured in a built complete edition back into the master.
Appendix L of the master names a page for every figure twice: in the L.2 entry
("Figure N. Title, page P. ...") and in the L.4 register ("| N | ... | P |"). The build's page
overlay prints the true pages in the PDF; this tool copies them into the master, so the text
and the book agree.
Usage: python3 -I atlas_writeback.py MASTER_IN COMPLETE_PDF MASTER_OUT [FIGURE_PAGE_LOCATORS.json]
       python3 -I atlas_writeback.py --verify MASTER_IN MASTER_OUT FIGURE_PAGE_LOCATORS.json
The second form proves MASTER_OUT differs from MASTER_IN only in Appendix L page numbers, and
that its 116 L.2 and 116 L.4 page numbers all equal the locator file.
Reads the page numbers from the PDF's L.4 register (the pages after the "L.4" heading). With the
locator file, every number must also equal its physical_pages entry. Fails unless all 116 figures
are found. Prints how many entries changed. The line count never changes."""
import sys, re, json

def pages_from_pdf(pdf):
    try:
        import pymupdf as fitz
    except ImportError:  # PyMuPDF older than 1.24 has only the fitz name
        import fitz
    d = fitz.open(pdf)
    start = [i for i, p in enumerate(d) if re.search(r'(?m)^L\.4\b', p.get_text())]
    assert start, 'no page with the L.4 heading'
    txt = '\n'.join(d[i].get_text() for i in range(start[-1], len(d)))
    pages = {}
    for m in re.finditer(r'(?m)^(\d{1,3})\n(?:.*\n){1,6}?(?:Distinguish|Transform|Bound|Preserve|Observe|Respond)\n(\d{2,4})$', txt):
        pages.setdefault(int(m.group(1)), int(m.group(2)))
    return pages

def write(lines, pages):
    """lines: master lines (list, changed in place). Returns [(line_no, old, new)]."""
    L0 = lines.index('APPENDIX L'); L1 = lines.index('APPENDIX M')
    out = []; seen2 = set(); seen4 = set()
    for i in range(L0 + 1, L1):
        l = lines[i]
        m = re.match(r'^Figure (\d+)\. (.*), page (\d+)\.(.*)$', l)
        if m:
            f = int(m.group(1)); seen2.add(f)
            new = re.sub(r', page \d+\.', ', page %d.' % pages[f], l, count=1)
        else:
            m = re.match(r'^\| (\d+) \| (.*) \| (\d+) \|$', l)
            if not (m and int(m.group(1)) in pages): continue
            f = int(m.group(1)); seen4.add(f)
            new = l[:l.rfind('| ', 0, len(l) - 1)] + '| %d |' % pages[f]
        if new != l: out.append((i + 1, l, new)); lines[i] = new
    assert len(seen2) == 116 and len(seen4) == 116, (len(seen2), len(seen4))
    return out

def verify(a_path, b_path, loc_path):
    A = open(a_path, encoding='utf-8').read().split('\n'); B = open(b_path, encoding='utf-8').read().split('\n')
    assert len(A) == len(B), 'line counts differ'
    loc = {int(k): v for k, v in json.load(open(loc_path))['physical_pages'].items()}
    L0 = B.index('APPENDIX L'); L1 = B.index('APPENDIX M')
    strip = lambda l: re.sub(r'(, page )\d+(\.)', r'\1#\2', re.sub(r'^(\| \d+ \| .* \| )\d+( \|)$', r'\1#\2', l))
    diff = [i for i in range(len(A)) if A[i] != B[i]]
    bad = [i + 1 for i in diff if not (L0 < i < L1) or strip(A[i]) != strip(B[i])]
    assert not bad, 'lines changed beyond Appendix L page numbers: %r' % bad[:10]
    seen = {}
    for i in range(L0 + 1, L1):
        m = re.match(r'^Figure (\d+)\. .*, page (\d+)\.', B[i]) or re.match(r'^\| (\d+) \| .* \| (\d+) \|$', B[i])
        if m and 1 <= int(m.group(1)) <= 116: seen.setdefault(int(m.group(1)), []).append(int(m.group(2)))
    wrong = {f: (v, loc.get(f)) for f, v in seen.items() if v != [loc.get(f)] * 2}
    assert sorted(seen) == list(range(1, 117)) and not wrong, 'atlas pages: %r' % wrong
    print('verified: %d lines differ, all Appendix L page numbers; 116 figures x 2 equal the locator file' % len(diff))

if __name__ == '__main__':
    if sys.argv[1] == '--verify':
        verify(*sys.argv[2:5]); sys.exit(0)
    src, pdf, dst = sys.argv[1:4]
    pages = pages_from_pdf(pdf)
    assert sorted(pages) == list(range(1, 117)), 'L.4 register in the PDF: %d figures' % len(pages)
    if len(sys.argv) > 4:
        loc = {int(k): v for k, v in json.load(open(sys.argv[4]))['physical_pages'].items()}
        bad = {k: (pages[k], loc.get(k)) for k in pages if pages[k] != loc.get(k)}
        assert not bad, 'PDF register disagrees with the locator file: %r' % bad
    lines = open(src, encoding='utf-8').read().split('\n'); n0 = len(lines)
    ch = write(lines, pages)
    assert len(lines) == n0
    open(dst, 'w', encoding='utf-8').write('\n'.join(lines))
    print('figures 116; master lines changed:', len(ch))
