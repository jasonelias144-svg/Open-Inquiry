"""Check, from the PDF itself, that each figure's anchor lies in the section FIGURE_SECTIONS_19.tsv
names, and that its plate comes after the anchor.

python3 -I anchorsections.py COMPLETE.pdf FIGURE_SECTIONS_19.tsv ANCHOR_GAP_CHECK_19.json
- Section headings are found in the PDF: a line set in DejaVuSerif-Bold at 14.3 pt whose text is a
  section number ("12.1", "B.9"). Chapter and appendix openings ("Chapter 12", "Appendix B", 20.7 pt
  bold) end the previous chapter's last section.
- The anchor's page comes from the PDF's own named destination, whose name is taken from the
  delivered ANCHOR_GAP_CHECK_19.json (that file is used only for the destination's name).
- The anchor must lie on or after the page of its section's heading and on or before the page where
  the next section or chapter opens.
- The plate is the page whose second line is "FIGURE N"; it must come after the anchor's page.
Prints mismatches and a histogram of plate page minus anchor page.
"""
import sys, re, json, collections, fitz

pdf, tsv, gapjson = sys.argv[1:4]
d = fitz.open(pdf)
names = d.resolve_names()
heads = []          # (page, label) in document order; label '12.1' or 'CH:12'
plates = {}
for i, p in enumerate(d):
    m = re.match(r'[^\n]*\nFIGURE (\d+)\n/\n', p.get_text())
    if m:
        plates[int(m.group(1))] = i + 1
        continue
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            s = l['spans'][0]
            t = ''.join(x['text'] for x in l['spans']).strip()
            if 'Bold' in s['font'] and abs(s['size'] - 14.3) < 0.2 and re.fullmatch(r'(\d+|[A-M])\.\d+', t):
                heads.append((i + 1, t))
            elif 'Bold' in s['font'] and abs(s['size'] - 20.7) < 0.3 and re.fullmatch(r'(Chapter \d+|Appendix [A-M])', t):
                heads.append((i + 1, 'CH:' + t.split()[1]))
want = {}
for line in open(tsv, encoding='utf-8'):
    if line.startswith('#') or line.startswith('figure\t'):
        continue
    f, ch, sec = line.rstrip('\n').split('\t')[:3]
    want[int(f)] = f'{ch}.{sec}'
gap = json.load(open(gapjson))
figs = [e for e in gap['editions'] if e['edition'] == 'Complete_Master'][0]['figures']
bad = []; hist = collections.Counter(); checked = 0
for e in figs:
    n = e['figure']; target = want[n]
    dest = names.get(e['destination'])
    if dest is None:
        bad.append((n, 'destination not in PDF', e['destination'])); continue
    apage = dest['page'] + 1
    idx = [k for k, (pg, lab) in enumerate(heads) if lab == target]
    if len(idx) != 1:
        bad.append((n, 'section heading found %d times' % len(idx), target)); continue
    k = idx[0]
    start = heads[k][0]
    end = heads[k + 1][0] if k + 1 < len(heads) else len(d)
    if not (start <= apage <= end):
        bad.append((n, 'anchor page %d outside %s (pages %d-%d)' % (apage, target, start, end)))
    if plates.get(n, 0) <= apage:
        bad.append((n, 'plate page %s not after anchor page %d' % (plates.get(n), apage)))
    hist[plates.get(n, 0) - apage] += 1; checked += 1
print('section headings found', sum(1 for h in heads if not h[1].startswith('CH:')), '| chapter openings', sum(1 for h in heads if h[1].startswith('CH:')))
print('figures checked', checked, 'of', len(figs), '| plates found', len(plates))
print('mismatches', len(bad))
for b in bad: print('  ', b)
print('plate minus anchor page:', dict(sorted(hist.items())))
