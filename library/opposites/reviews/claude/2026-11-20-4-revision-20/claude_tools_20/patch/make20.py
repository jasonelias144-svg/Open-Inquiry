#!/usr/bin/env python3
"""Make Master 20 from Master 19 final (Claude, Revision 20, 2026-11-20). Run with python3 -I.

  python3 -I make20.py MASTER_19_FINAL.txt OUTDIR

Writes OUTDIR/A_Mathematical_Theory_of_Opposites_Master_20.txt, OUTDIR/EDIT_LOG_20.tsv (one row
per edit) and OUTDIR/CHANGES_20.tsv (one row per changed line: old and new line), and prints
the count of edits by kind. The line count never changes. Every edit asserts what it expects
to find, so a wrong base or a wrong line stops the run.

Order:
  1. hand edits, edits_a.py to edits_d.py (READ_LOG_20 rows 2-51 and G1);
  2. rule passes: row 31 (Appendix F writes EX09's interval K), row 44 (one notation for the
     natural logarithm, \\log, declared at its first use), row 34 (callouts for chapter notes
     [101]-[120]), row 52 (Markdown emphasis and the letter Ł in Appendix L);
  3. Appendix L: row 53 (Figures 4/5, 14/15 and 33/34 renumbered so numbers follow page order)
     and row 7 (two locators in the common form).
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import edits_a, edits_b, edits_c, edits_d  # noqa: E402

BASE_SHA = '04c02870bc4dd8671e6c6a8d2ca13792166c4d9a734dcae607dffb52ca47a6a8'
SWAP = {4: 5, 5: 4, 14: 15, 15: 14, 33: 34, 34: 33}


def main(src, outdir):
    raw = open(src, 'rb').read()
    assert hashlib.sha256(raw).hexdigest() == BASE_SHA, 'base is not Master 19 final'
    text = raw.decode('utf-8')
    assert not text.endswith('\n') or True
    L = text.split('\n')
    orig = list(L)
    log = []

    def edit(n, old, new, count, row, kind):
        s = L[n - 1]
        c = s.count(old)
        assert c == count, f'line {n} row {row}: expected {count} of {old!r}, found {c}'
        L[n - 1] = s.replace(old, new)
        log.append((kind, n, row, old, new))

    # 1. hand edits
    for mod in (edits_a, edits_b, edits_c, edits_d):
        for n, old, new, count, row in mod.EDITS:
            edit(n, old, new, count, row, 'explicit')

    # 2a. row 31: Appendix F, F.8 to F.10, writes EX09's interval K, as Chapters 52-60 and 125 do
    k = 0
    for n in range(33718, 33800):
        c = L[n - 1].count(r'\mathcal K')
        if c:
            # a control word just before keeps a space: \subseteq\mathcal K -> \subseteq K
            new = re.sub(r'(\\[A-Za-z]+)?\\mathcal K', lambda m: m.group(1) + ' K' if m.group(1) else 'K', L[n - 1])
            log.append(('rule', n, 31, L[n - 1], new))
            L[n - 1] = new
            k += c
    assert k == 7, k
    assert r'\mathcal K' not in '\n'.join(L[33700:33900])

    # 2b. row 44: the natural logarithm is \log throughout (Chapter 27 declares it); its first
    # use, in Chapter 18, says which logarithm it is
    pat = re.compile(r'\\ln(?![A-Za-z])')
    total = 0
    for i, s in enumerate(L):
        c = len(pat.findall(s))
        if c:
            L[i] = pat.sub(r'\\log', s)
            log.append(('rule', i + 1, 44, r'\ln', r'\log'))
            total += c
    assert total == 24, total
    edit(7693, r'Let \(g(x)=\log x\) on the positive real numbers.',
         r'Let \(g(x)=\log x\), the natural logarithm, on the positive real numbers.', 1, 44, 'explicit')

    # 2c. row 34: chapter notes [101]-[120] get a callout at the end of the chapter's last
    # paragraph before its closing bridge paragraph, as in Chapters 121-132
    note_line = {}
    for i, s in enumerate(L):
        m = re.match(r'\[(\d+)\] ', s)
        if m and 101 <= int(m.group(1)) <= 120:
            note_line[int(m.group(1))] = i + 1
    assert sorted(note_line) == list(range(101, 121))
    for num, ln in sorted(note_line.items()):
        j = ln - 1
        while L[j - 1].strip() != 'SOURCE NOTE':
            j -= 1
        paras = []
        k2 = j - 1
        while len(paras) < 2:
            k2 -= 1
            if L[k2 - 1].strip():
                paras.append(k2)
        bridge, target = paras
        assert re.match(r'(Chapter \d+|Part X|A constructed whole)', L[bridge - 1]), (num, L[bridge - 1][:40])
        s = L[target - 1]
        whole = '\n'.join(L)
        # the note itself is the only place its number occurs, alone or in a combined callout
        assert s.endswith(('.', '?')) and whole.count(f'[{num}]') == 1, (num, s[-40:])
        assert not re.search(rf'\[(\d+,)*{num}(,\d+)*\]', whole.replace(f'[{num}] ', '')), num
        edit(target, s, s + f'[{num}]', 1, 34, 'rule')

    # 2d. row 52: Markdown emphasis instead of raw \emph in Appendix L; the letter Ł
    em = re.compile(r'\\emph\{([^{}*\\]+)\}')
    e = 0
    for i in range(34876, len(L)):
        c = len(em.findall(L[i]))
        if c:
            new = em.sub(r'*\1*', L[i])
            log.append(('rule', i + 1, 52, L[i], new))
            L[i] = new
            e += c
    assert e == 13 and r'\emph' not in '\n'.join(L), e

    # 3. Appendix L
    appendix_l(L, edit, log)

    # row 52, after the renumbering has moved the entry blocks: the letter Ł (one line)
    lk = [i + 1 for i, s in enumerate(L) if r'\L{}ukasiewicz' in s]
    assert len(lk) == 1 and lk[0] > L.index('L.2 Figures by family'), lk
    edit(lk[0], r'\L{}ukasiewicz', 'Łukasiewicz', 1, 52, 'explicit')

    assert len(L) == len(orig)
    out = '\n'.join(L)
    os.makedirs(outdir, exist_ok=True)
    mpath = os.path.join(outdir, 'A_Mathematical_Theory_of_Opposites_Master_20.txt')
    open(mpath, 'w', encoding='utf-8', newline='').write(out)
    with open(os.path.join(outdir, 'EDIT_LOG_20.tsv'), 'w', encoding='utf-8') as f:
        f.write('kind\tline\trow\told\tnew\n')
        for kind, n, row, old, new in log:
            f.write(f'{kind}\t{n}\t{row}\t{old}\t{new}\n')
    rows_by_line = {}
    for kind, n, row, old, new in log:
        rows_by_line.setdefault(n, []).append(str(row))
    with open(os.path.join(outdir, 'CHANGES_20.tsv'), 'w', encoding='utf-8') as f:
        f.write('line\trows\tmaster19final\tmaster20\n')
        for i, (a, b) in enumerate(zip(orig, L), 1):
            if a != b:
                rows = ','.join(dict.fromkeys(rows_by_line.get(i, ['?'])))
                f.write(f'{i}\t{rows}\t{a}\t{b}\n')
    changed = sum(1 for a, b in zip(orig, L) if a != b)
    kinds = {}
    for kind, *_ in log:
        kinds[kind] = kinds.get(kind, 0) + 1
    print('edits', len(log), kinds, 'changed lines', changed)
    print('Master 20', hashlib.sha256(out.encode('utf-8')).hexdigest())


def appendix_l(L, edit, log):
    start = L.index('L.2 Figures by family')
    l3 = L.index('L.3 Index by operation')
    l4 = L.index('L.4 Complete figure register')
    head = re.compile(r'^Figure (\d+)\. ')

    # row 7: two locators in the common "Chapter N, page P" form, as their plates print them.
    # Figure 10 keeps "Chapter 42, 53": its plate prints "CHAPTER 42, 53", and the build's
    # Appendix L parsers expect "Chapter <numbers and commas>, page".
    for num, old, new in ((3, 'Chapter 25.4, page 181.', 'Chapter 25, page 181.'),
                          (22, 'Chapter 53.7, page 373.', 'Chapter 53, page 373.')):
        n = [i + 1 for i in range(start, l3) if L[i].startswith(f'Figure {num}. ')]
        assert len(n) == 1
        edit(n[0], old, new, 1, 7, 'explicit')

    # row 53, L.2: renumber the six entries
    entry = {}
    for i in range(start, l3):
        m = head.match(L[i])
        if m:
            entry[int(m.group(1))] = i + 1
    assert sorted(entry) == list(range(1, 117))
    for num in sorted(SWAP):
        n = entry[num]
        edit(n, f'Figure {num}. ', f'Figure {SWAP[num]}. ', 1, 53, 'explicit')
    # within a family, keep entries in ascending order: swap the 3-line blocks of 14/15 and 33/34
    for a, b in ((14, 15), (33, 34)):
        na, nb = entry[a], entry[b]
        assert nb == na + 4 and L[na + 2] == '' and L[na - 2] == ''  # adjacent blocks
        for off in range(3):
            x, y = L[na - 1 + off], L[nb - 1 + off]
            L[na - 1 + off], L[nb - 1 + off] = y, x
            log.append(('explicit', na + off, 53, x, y))
            log.append(('explicit', nb + off, 53, y, x))
    # check: every family lists its figures in ascending order, and 4/5 stay in their families
    fam = []
    for i in range(start, l3):
        if re.match(r'^L\.2\.\d ', L[i]):
            fam.append([])
        m = head.match(L[i])
        if m:
            fam[-1].append(int(m.group(1)))
    assert all(f == sorted(f) for f in fam) and sorted(sum(fam, [])) == list(range(1, 117))

    # row 53, L.3: renumber the figure lists of the operations and keep them sorted
    for i in range(l3, l4):
        m = re.search(r'Figures? ([\d, ]+)\.$', L[i])
        if not m:
            continue
        nums = [int(x) for x in m.group(1).split(', ')]
        new = sorted(SWAP.get(x, x) for x in nums)
        if new != nums:
            old_s = m.group(0)
            new_s = old_s[:old_s.index(' ') + 1] + ', '.join(map(str, new)) + '.'
            edit(i + 1, old_s, new_s, 1, 53, 'explicit')

    # row 53, L.4: renumber the register rows and keep them in figure order
    row = re.compile(r'^\| (\d+) \| ')
    reg = {}
    for i in range(l4, len(L)):
        m = row.match(L[i])
        if m:
            reg[int(m.group(1))] = i + 1
    assert sorted(reg) == list(range(1, 117))
    for a, b in ((4, 5), (14, 15), (33, 34)):
        na, nb = reg[a], reg[b]
        assert nb == na + 1
        xa, xb = L[na - 1], L[nb - 1]
        ya = xb.replace(f'| {b} | ', f'| {a} | ', 1)
        yb = xa.replace(f'| {a} | ', f'| {b} | ', 1)
        L[na - 1], L[nb - 1] = ya, yb
        log.append(('explicit', na, 53, xa, ya))
        log.append(('explicit', nb, 53, xb, yb))
    pages = []
    for i in range(l4, len(L)):
        m = row.match(L[i])
        if m:
            pages.append((int(m.group(1)), int(L[i].rstrip(' |').split('|')[-1])))
    assert [p[0] for p in pages] == list(range(1, 117))
    assert all(pages[i][1] <= pages[i + 1][1] for i in range(115)), 'register pages not in figure order'
    # each title keeps its page: the L.2 entry and the L.4 row for one number agree
    for i in range(start, l3):
        m = head.match(L[i])
        if m:
            num = int(m.group(1))
            mt = re.match(r'^Figure \d+\. (.*)\. (?:Chapters? |Appendix ).*page (\d+)\.$', L[i])
            assert mt, L[i]
            title, page = mt.group(1), mt.group(2)
            r = [s for s in L[l4:] if s.startswith(f'| {num} | ')][0]
            assert f'| {title} |' in r and r.rstrip(' |').endswith(page), (num, title, r)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
