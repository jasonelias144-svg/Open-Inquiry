"""Check the page printed for each figure in Appendix L (Atlas of Figures) against the page the
figure's plate is actually on (reports/FIGURE_PAGE_LOCATORS_18.json of the package).
Usage: atlaspages.py PACKAGE_DIR PDF [PDF ...]"""
import sys, fitz, re, json
loc = {int(k): v for k, v in json.load(open(sys.argv[1] + '/reports/FIGURE_PAGE_LOCATORS_18.json'))['physical_pages'].items()}
for p in sys.argv[2:]:
    d = fitz.open(p); i0 = [i for i, pg in enumerate(d) if 'Atlas of Figures' in pg.get_text() and 'L.1' in pg.get_text()][0]
    body = ' '.join(' '.join(d[j].get_text().split()) for j in range(i0, len(d))); found = {}
    for m in re.finditer(r'Figure (\d+)\.\s', body):
        pm = re.search(r'\bpage (\d+)\.', body[m.end():m.end() + 400])
        if pm: found.setdefault(int(m.group(1)), set()).add(int(pm.group(1)))
    bad = {n: (s, loc[n]) for n, s in found.items() if s != {loc[n]}}
    print(p.split('/')[-1], 'figures with a page in the atlas:', len(found), 'disagreeing with the plate page:', bad)
