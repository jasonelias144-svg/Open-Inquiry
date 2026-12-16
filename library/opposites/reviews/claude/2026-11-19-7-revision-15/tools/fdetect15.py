# Claude, Revision 15: single letters standing alone in prose, outside markup,
# Chapter 1 to Appendix L (code blocks and multi-line displays skipped).
# Usage: python3 -I fdetect15.py MASTER OUT_JSON
import re, sys, json, collections
L = open(sys.argv[1], encoding='utf8').read().split('\n')
start = next(i for i, l in enumerate(L) if l.strip() == 'CHAPTER 1')
stop = next(i for i, l in enumerate(L) if l.strip() == 'APPENDIX L')
GR = 'α-ωΑ-Ωϕϵϑ'
LET = re.compile(r"(?<![\w\\/.:#@'’$-])([A-Za-z" + GR + r"])(['′’]*)(?![\w-])")
GREEKANY = re.compile('[' + GR + ']')
inb = disp = False; hits = []
for i in range(start, stop):
    s = L[i]
    if s.startswith('```'): inb = not inb; continue
    if inb: continue
    if disp:
        if '\\]' in s: disp = False; s = s.split('\\]', 1)[1]
        else: continue
    if '\\[' in s and '\\]' not in s.split('\\[', 1)[1]: disp = True; s = s.split('\\[', 1)[0]
    t = re.sub(r'\\\[.*?\\\]', '\ue001', s); t = re.sub(r'\\\(.*?\\\)', '\ue000', t)
    t = re.sub(r'https?://\S+', '\ue002', t); t = re.sub(r'`[^`]*`', '\ue003', t)
    for m in LET.finditer(t):
        c = m.group(1)
        if c in 'aI' and not m.group(2): continue
        pre = re.findall(r"[\w\ue000-\ue003]+", t[:m.start()])
        nxt = re.findall(r"[\w\ue000-\ue003]+", t[m.end():])
        hits.append({'line': i + 1, 'tok': m.group(0), 'prev': pre[-1] if pre else '', 'next': nxt[0] if nxt else '',
                     'ctx': t[max(0, m.start() - 40):m.end() + 40]})
json.dump(hits, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
lat = [h for h in hits if not GREEKANY.match(h['tok'])]; gr = [h for h in hits if GREEKANY.match(h['tok'])]
print('Latin', len(lat), 'on', len({h['line'] for h in lat}), 'lines;', 'Greek', len(gr), 'on', len({h['line'] for h in gr}), 'lines')
print('A (capital) hits', sum(h['tok'] == 'A' for h in hits))
print(collections.Counter(h['tok'] for h in hits).most_common(60))
