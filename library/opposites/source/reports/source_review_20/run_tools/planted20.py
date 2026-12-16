"""Planted faults for check20.py: each makes one faulty copy of Master 20 (or of CHANGES_20.tsv)
and confirms that the intended check fails on it.
Usage: python3 -I planted20.py CHECK20 MASTER19FINAL MASTER20 CHANGES_20.tsv READ_LOG_20.tsv OUTDIR
"""
import os
import subprocess
import sys

check, m19, m20, ch, log, out = sys.argv[1:7]
os.makedirs(out, exist_ok=True)
B = open(m20, encoding='utf-8').read().split('\n')
C = open(ch, encoding='utf-8').read().split('\n')


def find(sub, start=0):
    for i in range(start, len(B)):
        if sub in B[i]:
            return i
    raise SystemExit(f'planted: {sub!r} not found')


def repl(L, sub, new):
    i = find(sub)
    L = list(L)
    L[i] = L[i].replace(sub, new, 1)
    return L


def l2():
    return B.index('L.2 Figures by family')


faults = []
# (name, intended check, master lines, changes lines)
L = list(B); L[9] = L[9] + ' '
faults.append(('unlisted change', 'D1', L, C))
C2 = list(C); C2[1] = C2[1].split('\t')[0] + '\t99\t' + '\t'.join(C2[1].split('\t')[2:])
faults.append(('unknown row', 'D2', B, C2))
L = repl(B, r'Action \(a\) enables', r'Action \(a enables')
faults.append(('broken delimiter', 'D3', L, C))
faults.append(('command run into a letter', 'D3', repl(B, r'I\subseteq K', r'I\subseteqK'), C))
faults.append(('\\ln back', 'D4', repl(B, r'\(y=\log x\)', r'\(y=\ln x\)'), C))
faults.append(('doubled-bar norm', 'D4', repl(B, r'\min(\lambda,1)\|(x,y)\|^{2}', r'\min(\lambda,1)||(x,y)||^{2}'), C))
faults.append(('raw \\emph', 'D4', repl(B, 'action *wait*', r'action \emph{wait}'), C))
faults.append(('\\mathcal H in Appendix L', 'D4', repl(B, r'rays span \(H\)', r'rays span \(\mathcal H\)'), C))
faults.append(('comma inside formula', 'D4', repl(B, r'For \(\lambda\leq1\), a', r'For \(\lambda\leq1,\) a'), C))
faults.append(('Codex back', 'D5', repl(B, 'The phrase “Firm in boundary', 'The Codex\'s phrase “Firm in boundary'), C))
faults.append(('Method source back', 'D5', repl(B, '[121] The method returns', "[121] Selected passages in the project's Method source inform it. The method returns"), C))
faults.append(('callout [107] removed', 'D6', repl(B, 'every question.[107]', 'every question.'), C))
faults.append(('callout [110] doubled', 'D6', repl(B, 'or do.[110]', 'or do.[110][110]'), C))
faults.append(('plain a back', 'D7', repl(B, r'changing \(a\) matters', 'changing a matters'), C))
faults.append(('plain P back', 'D8', repl(B, r'\Pr(s,t\mid a,b)=\frac', r'P(s,t\mid a,b)=\frac'), C))
faults.append(('B.8 probability back', 'D8', repl(B, r'| \(P\) | Predicate; projector |', r'| \(P\) | Predicate; probability notation; projector |'), C))
L = list(B); i = find('| 4 | The same matrix'); L[i], L[i + 1] = L[i + 1], L[i]
faults.append(('L.4 rows out of order', 'D9', L, C))
faults.append(('L.2 page differs', 'D9', repl(B, 'can lose its inverse. Chapter 28, page 203.', 'can lose its inverse. Chapter 28, page 204.'), C))
faults.append(('L.3 list unsorted', 'D9', repl(B, 'Figures 2, 4, 104, 109.', 'Figures 4, 2, 104, 109.'), C))
faults.append(('L.3 wrong figure', 'D9', repl(B, 'Figures 10, 13, 14, 52.', 'Figures 10, 13, 15, 52.'), C))
faults.append(('L.2 family out of order', 'D9', None, C))
faults.append(('Chapter 101 R back', 'D10', repl(B, r'Then \(r=0.8\ \mathrm{m}\)', r'Then \(R=0.8\ \mathrm{m}\)'), C))
L = list(B); i = find(r'inside \(K\)', B.index('F.8 Disturbance reserve under an explicit feedback')); L[i] = L[i].replace(r'inside \(K\)', r'inside \(\mathcal K\)', 1)
faults.append(('Appendix F \\mathcal K back', 'D10', L, C))

# family order: swap the 3-line blocks of Figures 14 and 15 back, keeping L.4 as is
L = list(B); a = find('Figure 14. A reference', l2()); b = find('Figure 15. Resonance', l2())
for off in range(3):
    L[a + off], L[b + off] = L[b + off], L[a + off]
faults[[f[0] for f in faults].index('L.2 family out of order')] = ('L.2 family out of order', 'D9', L, C)

ok = 0
for k, (name, chk, L, CC) in enumerate(faults, 1):
    mp = os.path.join(out, f'm{k:02d}.txt'); cp = os.path.join(out, f'c{k:02d}.tsv')
    open(mp, 'w', encoding='utf-8', newline='').write('\n'.join(L))
    open(cp, 'w', encoding='utf-8', newline='').write('\n'.join(CC))
    r = subprocess.run([sys.executable, '-I', check, m19, mp, cp, log], capture_output=True, text=True)
    failed = {ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith('FAIL')}
    caught = chk in failed
    ok += caught
    print('caught ' if caught else 'MISSED ', f'{k:02d} {name}: intended {chk}; failing {sorted(failed)}')
print(f'{ok}/{len(faults)} planted faults caught by their intended check')
sys.exit(0 if ok == len(faults) else 1)
