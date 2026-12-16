"""Show where words occur in the page texts. python3 -I ctx.py pages.json word[:page] ...
Matches the word with any whitespace or a hyphen-newline inside it (case-insensitive)."""
import sys, json, re
P = json.load(open(sys.argv[1]))
for arg in sys.argv[2:]:
    w, _, pg = arg.partition(':')
    pat = re.compile(r'[-\s]*'.join(map(re.escape, w)), re.I)
    rng = [int(pg) - 1] if pg else range(len(P))
    for i in rng:
        for m in pat.finditer(P[i]['text']):
            t = P[i]['text']
            print(f'[{w} p{i+1}]', repr(t[max(0, m.start() - 70):m.end() + 50]))
