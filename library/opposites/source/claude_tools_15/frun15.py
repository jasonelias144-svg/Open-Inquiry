# Run the Revision 15 proposer over Chapter 1 to Appendix L and dump every decision.
# Usage: python3 -I frun15.py MASTER OUT_JSON
import json, sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fprop15, overrides15 as OV
fprop15.FORCE = OV.FORCE; fprop15.KEEPR = OV.KEEPR
L = open(sys.argv[1], encoding='utf8').read().split('\n')
start = next(i for i, l in enumerate(L) if l.strip() == 'CHAPTER 1')
stop = next(i for i, l in enumerate(L) if l.strip() == 'APPENDIX L')
inb = disp = False; out = []
for i in range(start, stop):
    s = L[i]
    if s.startswith('```'): inb = not inb; continue
    if inb: continue
    if disp:
        if '\\]' in s: disp = False
        continue
    if '\\[' in s and '\\]' not in s.split('\\[', 1)[1]: disp = True; continue
    new, dec = fprop15.propose15(s, i + 1, skip=lambda n, c: c in OV.KEEP.get(n, ()), prev_line=L[i - 1] if L[i - 1].strip() and not L[i - 1].startswith(('|', '```')) and not s.startswith('|') else '', next_line=L[i + 1] if L[i + 1].strip() and not L[i + 1].startswith(('|', '```', '\\[')) and not s.startswith('|') else '')
    if dec or new != s: out.append({'line': i + 1, 'old': s, 'new': new, 'dec': dec})
json.dump(out, open(sys.argv[2], 'w', encoding='utf8'), ensure_ascii=False, indent=0)
ch = [o for o in out if o['old'] != o['new']]
print('lines with decisions', len(out), 'changed', len(ch))
c = collections.Counter((d['kind'], d['mark'], d['reason'] if not d['mark'] or d['kind'] != 'letter' else 'letter') for o in out for d in o['dec'])
for k, v in sorted(c.items(), key=lambda x: -x[1]): print(v, k)
