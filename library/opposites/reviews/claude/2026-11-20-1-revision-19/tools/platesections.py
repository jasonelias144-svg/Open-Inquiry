"""For each numbered plate: the section the build anchors it in, and the sections its own text cites.
Usage: python3 -I platesections.py master.txt numbered_plates.pdf
The anchor section is computed with the build's own rule (TOO_retypeset_pipeline_15.py,
target_section): words of 4+ letters from the first 80 characters after CHAPTER in the
plate text, matched against the chapter's section headings; most shared words wins,
the first section when none is shared. Cited sections are every "Chapter C.S" in the
plate's text for its own chapter C."""
import sys, re
try:
    import pymupdf as fitz
except ImportError:  # PyMuPDF older than 1.24 has only the fitz name
    import fitz
master, plates = sys.argv[1], sys.argv[2]
text = open(master, encoding='utf-8').read()
text = text[text.index('\nINTRODUCTION\n')+1:].split('\nHow this book was made\n', 1)[0]
pos = [(m.start(), int(m.group(1))) for m in re.finditer(r'^CHAPTER (\d+)\s*$', text, re.M)]
pos += [(m.start(), None) for m in re.finditer(r'^APPENDIX ([A-M])\s*$', text, re.M)]
pos.sort()
chunks = {}
for i, (p, ch) in enumerate(pos):
    if ch is not None:
        chunks[ch] = text[p:pos[i+1][0] if i+1 < len(pos) else len(text)]
STOP = {'figure','chapter','theory','opposites','where','does','what','same','different','from','with','into','when','versus','under','more','than','some','another'}
def target_section(ch, content, title):
    t = title.lower()
    sec = list(re.finditer(r'^' + re.escape(str(ch)) + r'\.(\d+)\s+([^\n]+)$', content, re.M))
    if not sec:
        return None, None
    terms = set(re.findall(r'[a-z]{4,}', t)) - STOP
    best = (0, int(sec[0].group(1)))
    for s in sec:
        score = len(terms & set(re.findall(r'[a-z]{4,}', s.group(2).lower())))
        if score > best[0]:
            best = (score, int(s.group(1)))
    return best[1], best[0]
rows = []
for pagenum, p in enumerate(fitz.open(plates), 1):
    full = p.get_text().replace('\n', ' ')
    info = full[:600]
    cm = re.search(r'CHAPTER\s+(\d+)(?:\.(\d+))?', info, re.I)
    if not cm:
        continue
    ch = int(cm.group(1))
    fig = re.search(r'FIGURE\s+(\d+)', info).group(1)
    title = info.split('CHAPTER', 1)[-1][:80]
    sec, score = target_section(ch, chunks.get(ch, ''), title)
    cited = sorted({int(m.group(1)) for m in re.finditer(r'Chapter\s+' + str(ch) + r'\.(\d+)', full)})
    rows.append((int(fig), ch, sec, score, cited))
rows.sort()
far = [r for r in rows if r[4] and r[2] not in r[4]]
print('numbered plates', len(rows), '| anchored by fallback (no shared word)', sum(1 for r in rows if r[3] == 0),
      '| cite a section of their own chapter', sum(1 for r in rows if r[4]), '| anchored in a section they do not cite', len(far))
print('figure\tchapter\tanchor_section\tshared_words\tcited_sections')
for r in rows:
    print(f'{r[0]}\t{r[1]}\t{r[2]}\t{r[3]}\t{",".join(map(str, r[4]))}' + ('\t<- not cited' if r in far else ''))
