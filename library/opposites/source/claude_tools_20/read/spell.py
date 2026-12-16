"""List words of the book that a general English dictionary does not know, with counts and pages.
python3 -I spell.py pages.json pylib_dir out.tsv"""
import sys, json, re, collections
sys.path.insert(0, sys.argv[2])
from spellchecker import SpellChecker
P = json.load(open(sys.argv[1]))
sp = SpellChecker()
cnt = collections.Counter(); pages = collections.defaultdict(list)
for i, p in enumerate(P):
    t = re.sub(r'-\n(?=[a-z])', '', p['text'])
    for w in re.findall(r"[A-Za-z][A-Za-z'’]*[A-Za-z]|[A-Za-z]", t):
        w2 = w.replace('’', "'")
        if w2.endswith("'s"): w2 = w2[:-2]
        lw = w2.lower()
        cnt[(lw)] += 1
        if len(pages[lw]) < 6 and (not pages[lw] or pages[lw][-1] != i + 1): pages[lw].append(i + 1)
unknown = sp.unknown(list(cnt))
rows = sorted((cnt[w], w) for w in unknown)
with open(sys.argv[3], 'w') as f:
    for c, w in rows:
        f.write(f'{c}\t{w}\t{",".join(map(str, pages[w]))}\n')
print(len(cnt), 'distinct words;', len(rows), 'unknown;', sum(1 for c, w in rows if c <= 2), 'seen once or twice')
