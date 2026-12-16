"""Plant one fault per case in a copy of Master 19 and confirm check19.py catches it with the
intended check (and no other check fails). Usage: python3 -I planted.py M18 M19 PATCH LOG LOCATORS OUTDIR (finds check19.py beside it or in ../tools)"""
import sys, re, subprocess, os
m18, m19, patch, log, loc, outd = sys.argv[1:7]
here = os.path.dirname(os.path.abspath(__file__))
CHECK = next(c for c in (os.path.join(here, 'check19.py'), os.path.join(here, '..', 'tools', 'check19.py')) if os.path.exists(c))
A = open(m18, encoding='utf-8').read().split('\n')
B0 = open(m19, encoding='utf-8').read().split('\n')
P0 = open(patch, encoding='utf-8').read().split('\n')
rows0 = {int(r.split('\t')[0]): r.split('\t')[1] for r in P0[1:] if r}
def find(pred, start=1):
    for i in range(start, len(B0) + 1):
        if pred(i, B0[i-1]): return i
    raise SystemExit('no line for a planted fault')
changed = sorted(rows0)
def first_changed(pat): return next(i for i in changed if re.search(pat, B0[i-1]))
ch109 = B0.index('CHAPTER 109') + 1
L0 = B0.index('APPENDIX L'); I0 = B0.index('APPENDIX I')
cases = [
 ('C1+', 'a line deleted (later lines shift, so other checks may fail too)', lambda B: B.__delitem__(500), True),
 ('C1', 'a line changed but not in the patch list', lambda B: B.__setitem__(99, B[99] + ' x'), False),
 ('C2', 'a patch row naming read_log row 999', None, 'row999'),
 ('C3', 'a closing \\) dropped', lambda B: B.__setitem__(first_changed(r'\\\(\\\{\\text\{Mira')-1, B[first_changed(r'\\\(\\\{\\text\{Mira')-1].replace('\\}\\)', '\\}', 1)), True),
 ('C3', 'a brace left open in a formula', lambda B: B.__setitem__(first_changed(r'\\\(\\mathbb F_2\\\)')-1, B[first_changed(r'\\\(\\mathbb F_2\\\)')-1].replace('\\(\\mathbb F_2\\)', '\\(\\mathbb{F_2\\)', 1)), True),
 ('C4', 'two formulas run together', lambda B: B.__setitem__(first_changed(r'\\\(V_2\\\)')-1, B[first_changed(r'\\\(V_2\\\)')-1].replace('\\(V_2\\)', '\\(V\\),\\(2\\)', 1)), True),
 ('C4', '\\ldots run into a letter', lambda B: B.__setitem__(first_changed(r'\\ldots b_')-1, B[first_changed(r'\\ldots b_')-1].replace('\\ldots b_', '\\ldotsb_', 1)), True),
 ('C5', 'a plain tuple (3,1)', lambda B: B.__setitem__(first_changed(r'\\\(\(3,1\)\\\)')-1, B[first_changed(r'\\\(\(3,1\)\\\)')-1].replace('\\((3,1)\\)', '(3,1)', 1)), True),
 ('C5', 'a plain interval [0,1]', lambda B: B.__setitem__(first_changed(r'\\\(\[0,1\]\\\)')-1, B[first_changed(r'\\\(\[0,1\]\\\)')-1].replace('\\([0,1]\\)', '[0,1]', 1)), True),
 ('C6', '\\mathrm{Mira} back', lambda B: B.__setitem__(first_changed(r'\\text\{Mira\}')-1, B[first_changed(r'\\text\{Mira\}')-1].replace('\\text{Mira}', '\\mathrm{Mira}', 1)), True),
 ('C6', 'a plain {Mira,Sol}', lambda B: B.__setitem__(first_changed(r'\\\(\\\{\\text\{Mira\},\\text\{Sol\}\\\}\\\)')-1, B[first_changed(r'\\\(\\\{\\text\{Mira\},\\text\{Sol\}\\\}\\\)')-1].replace('\\(\\{\\text{Mira},\\text{Sol}\\}\\)', '{Mira,Sol}', 1)), True),
 ('C7', 'colour in prose', lambda B: B.__setitem__(first_changed(r'\bcolor\b')-1, B[first_changed(r'\bcolor\b')-1].replace('color', 'colour', 1)), True),
 ('C8', 'one L.2 page number changed', lambda B: B.__setitem__(next(i for i in range(L0, len(B)) if re.match(r'^Figure 40\. ', B[i])), re.sub(r', page (\d+)\.', lambda m: ', page %d.' % (int(m.group(1)) + 1), B[next(i for i in range(L0, len(B)) if re.match(r'^Figure 40\. ', B[i]))], count=1)), True),
 ('C9', 'a space back in an address', lambda B: B.__setitem__(first_changed('Chapter3.pdf')-1, B[first_changed('Chapter3.pdf')-1].replace('Chapter3.pdf', 'Chapter 3.pdf', 1)), True),
 ('C9', 'a no-break space inside an address', lambda B: B.__setitem__(find(lambda i, l: 'BachJS/BWV1080' in l)-1, B[find(lambda i, l: 'BachJS/BWV1080' in l)-1].replace('BachJS/BWV1080', 'BachJS/BWV\u00a01080', 1)), True),
 ('C10', 'BWV1080 back in prose', lambda B: B.__setitem__(first_changed('BWV\u00a01080')-1, B[first_changed('BWV\u00a01080')-1].replace('BWV\u00a01080', 'BWV1080', 1)), True),
 ('C10', 'a glossary headword not bold', lambda B: B.__setitem__(next(i for i in range(I0, len(B)) if B[i].startswith('**Witness** — ')), B[next(i for i in range(I0, len(B)) if B[i].startswith('**Witness** — '))].replace('**Witness** — ', 'Witness — ', 1)), True),
 ('C11', 'a bare D in Chapter 109', lambda B: B.__setitem__(first_changed(r'response to \\\(D\\\)')-1, B[first_changed(r'response to \\\(D\\\)')-1].replace('response to \\(D\\)', 'response to D', 1)), True),
 ('C7', 'metres/second back', lambda B: B.__setitem__(first_changed('meters/second')-1, B[first_changed('meters/second')-1].replace('meters/second', 'metres/second', 1)), True),
 ('C9', 'a source note ending "URL ." again', lambda B: B.__setitem__(first_changed(r'Suspension\.html$')-1, B[first_changed(r'Suspension\.html$')-1] + ' .'), True),
 ('C10', 'BWV 1080 with an ordinary space', lambda B: B.__setitem__(first_changed('Fuge, BWV\u00a01080:')-1, B[first_changed('Fuge, BWV\u00a01080:')-1].replace('BWV\u00a01080', 'BWV 1080', 1)), True),
 ('C12', 'an unpaired ** in prose', lambda B: B.__setitem__(first_changed(r'\bcanceling\b')-1, B[first_changed(r'\bcanceling\b')-1].replace('canceling', '**canceling', 1)), True),
]
ok = 0
for k, (want, what, f, regen) in enumerate(cases, 1):
    B = list(B0); P = list(P0)
    if regen == 'row999':
        P[1] = '\t'.join([P[1].split('\t')[0], '999'] + P[1].split('\t')[2:])
    else:
        f(B)
        if regen is True and len(B) == len(B0):
            P = ['line\trows\tmaster18\tmaster19']
            for i in range(1, len(B) + 1):
                if A[i-1] != B[i-1]: P.append('%d\t%s\t%s\t%s' % (i, rows0.get(i, '118'), A[i-1], B[i-1]))
    mp = os.path.join(outd, 'm19_fault%02d.txt' % k); pp = os.path.join(outd, 'patch_fault%02d.tsv' % k)
    open(mp, 'w', encoding='utf-8').write('\n'.join(B)); open(pp, 'w', encoding='utf-8').write('\n'.join(P))
    r = subprocess.run([sys.executable, '-I', CHECK, m18, mp, pp, log, loc], capture_output=True, text=True)
    failed = [l.split()[1] for l in r.stdout.split('\n') if l.startswith('FAIL')]
    good = (want[:-1] in failed) if want.endswith('+') else (failed == [want])
    ok += good
    print('%s fault %2d %-4s %-44s caught by: %s' % ('OK  ' if good else 'BAD ', k, want, what, ', '.join(failed) or 'nothing'))
print('%d of %d planted faults caught by exactly the intended check' % (ok, len(cases)))
sys.exit(0 if ok == len(cases) else 1)
