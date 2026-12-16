#!/usr/bin/env bash
# checks_20R.sh RET R19 SENT_MASTER_20 LEAN: every scripted check of the Revision 20 return, with its output.
#   RET   the four archives of the return as received, extracted into RET/source, RET/pdf, RET/digital, RET/review_evidence
#   R19   ChatGPT's Revision 19 return, extracted (pdf/, logs/, atlas/)
#   SENT_MASTER_20  the Master 20 Claude sent;  LEAN  the lean/ folder of this repository
# Needs python3 with PyMuPDF. Run from anywhere; the tools are found next to this script.
# For a volume, urlocc2.py's lists of addresses not printed, or printed a different number of times
# than the master has them, are left out: a volume prints only its own chapters.
set -uo pipefail
RET=$1; R19=$2; SENT=$3; LEAN=$4; T=$(cd "$(dirname "$0")" && pwd)
M19F=$RET/source/source/A_Mathematical_Theory_of_Opposites_Master_19_final.txt
M20=$RET/source/source/A_Mathematical_Theory_of_Opposites_Master_20.txt
M20F=$RET/source/source/A_Mathematical_Theory_of_Opposites_Master_20_final.txt
C20=$RET/pdf/pdf/AMTO_Revision_20_Complete.pdf; C19=$R19/pdf/AMTO_Revision_19_Complete.pdf
py() { python3 -I -B -W ignore "$@"; }
run() { echo; echo "\$ $*" | sed "s|$RET|<return>|g; s|$R19|<r19>|g; s|$T|tools|g; s|$SENT|<sent>/Master_20.txt|g; s|$LEAN|<repo>/lean|g"; "$@" 2>&1; }

echo "## Their SHA256SUMS_REVISION_20.txt against every file in the four archives as received"
py - "$RET" <<'PY'
import hashlib, os, sys
R = sys.argv[1]; dirs = ['source', 'pdf', 'digital', 'review_evidence']
rows = [l.rstrip('\n').split('  ', 1) for l in open(R + '/source/SHA256SUMS_REVISION_20.txt') if l.strip()]
listed = {p for _, p in rows}; ok = bad = 0
for h, p in rows:
    for d in dirs:
        f = os.path.join(R, d, p)
        if os.path.isfile(f):
            if hashlib.sha256(open(f, 'rb').read()).hexdigest() == h: ok += 1
            else: bad += 1; print('BAD', d, p)
unl = [os.path.relpath(os.path.join(r, f), os.path.join(R, d)) for d in dirs for r, _, fs in os.walk(os.path.join(R, d)) for f in fs]
unl = [x for x in unl if x not in listed and x != 'SHA256SUMS_REVISION_20.txt']
print('file copies checked:', ok, '| hash mismatches:', bad, '| files not listed:', len(unl))
PY

echo; echo "## K1 masters"
run sha256sum "$M19F" "$M20" "$M20F" "$SENT"
run cmp "$M20" "$SENT" && echo "identical"
py - "$M20" "$M20F" <<'PY'
import sys, re
a = open(sys.argv[1], encoding='utf-8').read().split('\n'); b = open(sys.argv[2], encoding='utf-8').read().split('\n')
ch = [i for i in range(len(a)) if a[i] != b[i]]
only = all(re.sub(r'page \d+', 'page #', a[i]) == re.sub(r'page \d+', 'page #', b[i]) or a[i].split('|')[:-2] == b[i].split('|')[:-2] for i in ch)
print('Master 20 -> 20 final: lines', len(a) - 1, len(b) - 1, '| changed', len(ch), '| all Appendix L page fields:', only, '| lines', ch[0] + 1, 'to', ch[-1] + 1)
PY

echo; echo "## K2/K5 plates, cross-references, registers, Appendix L, anchors"
run py "$T/plates2.py" "$C19" "$C20"
py - "$M20F" "$C20" <<'PY'
import sys, re, fitz
b = open(sys.argv[1], encoding='utf-8').read().split('\n'); r1 = {}; r2 = {}
for l in b[34000:]:
    m = re.match(r'Figure (\d+)\. .*page (\d+)\.\s*$', l)
    if m: r1[int(m.group(1))] = m.group(2)
    m = re.match(r'\| (\d+) \|.*\| (\d+) \|\s*$', l)
    if m and int(m.group(1)) <= 116: r2.setdefault(int(m.group(1)), m.group(2))
pl = {}
for p in fitz.open(sys.argv[2]):
    t = p.get_text(); m = re.search(r'^FIGURE (\d+)\n/\n', t, re.M)
    if m: pl[int(m.group(1))] = (p.number, [s.strip() for s in t.split('\n') if s.strip().isdigit()][-1])
order = [n for n, _ in sorted(pl.items(), key=lambda x: x[1][0])]
print('plates', len(pl), '| numbers rise with the page:', order == sorted(order), '| registers', len(r1), len(r2),
      '| entries equal to the printed page:', sum(1 for n in pl if r1.get(n) == pl[n][1] == r2.get(n)))
PY
run py "$T/lops.py" "$M20F"
run py "$T/anchorsections.py" "$C20" "$RET/source/FIGURE_SECTIONS_20.tsv" "$RET/source/build/ANCHOR_GAP_CHECK_20.json"
py - "$RET/source/atlas/Atlas_of_Figures_20.json" "$C20" <<'PY'
import sys, json, re, fitz
a = json.load(open(sys.argv[1]))
print('public atlas chapters:', {r['number']: r['chapter'] for r in a['figures'] if r['number'] in (3, 10, 22)})
for p in fitz.open(sys.argv[2]):
    t = p.get_text().replace('\n', ' ')
    if 'Figure 37. The join is a span' in t:
        i = t.index('Hence'); print('Figure 37 reading, page', p.number + 1, ':', ' '.join(t[i - 40:i + 30].split()))
PY

echo; echo "## K3 web addresses and note indents"
for v in Complete Volume_I Volume_II Volume_III; do
  if [ $v = Complete ]; then run py "$T/urlocc2.py" "$M20F" "$RET/pdf/pdf/AMTO_Revision_20_$v.pdf"
  else run py "$T/urlocc2.py" "$M20F" "$RET/pdf/pdf/AMTO_Revision_20_$v.pdf" | grep -v -E 'never printed|different number'; fi
  run py "$T/noteindent2.py" "$R19/pdf/AMTO_Revision_19_$v.pdf" "$RET/pdf/pdf/AMTO_Revision_20_$v.pdf"
done
run py "$T/urlocc2.py" "$M19F" "$C19"
py - "$RET/source/logs/Complete_Master_xelatex.log" "$R19/logs/Complete_Master_xelatex.log" <<'PY'
import sys, re
for f, lab in zip(sys.argv[1:], ('Revision 20', 'Revision 19')):
    t = open(f, encoding='utf-8', errors='replace').read()
    b = re.findall(r'Underfull \\hbox \(badness (\d+)\) in paragraph at lines \d+--\d+\n(.*?)\n\s*\[\]', t, re.S)
    print(lab, 'underfull lines', len(b),
          '| badness of 5000 or more:', sorted(int(x) for x, _ in b if int(x) >= 5000),
          '| overfull', t.count('Overfull'), '| missing characters', t.count('Missing character'))
PY

run py "$T/underfull.py" "$R19/logs/Complete_Master_xelatex.log" "$M19F"
run py "$T/underfull.py" "$RET/source/logs/Complete_Master_xelatex.log" "$M20F"

echo; echo "## K4 figure records and the text export"
run py "$T/exportcheck.py" "$RET/source/text/A_Mathematical_Theory_of_Opposites_20.md" "$M20F"
echo "raw \\emph{ or \\L{} in the export: $(grep -o -E '\\emph\{|\\L\{\}' "$RET/source/text/A_Mathematical_Theory_of_Opposites_20.md" | wc -l)"
echo "... in the figure records: $(cat "$RET/source/atlas/source_figures_15.json" "$RET/source/atlas/Atlas_of_Figures_20.json" "$RET/source/atlas/Atlas_of_Figures_20.tsv" | grep -o -E 'emph\{|\\L\{\}' | wc -l)"
grep -n "AMTO_MASTER" "$RET/source/tools/synchronize_figure_records_20.py" | head -1
py - "$RET/source/atlas/Atlas_of_Figures_20.json" "$RET/source/atlas/figure_mapping_15.json" "$RET/source/atlas/source_figures_15.json" "$R19/atlas/Atlas_of_Figures_19.json" <<'PY'
import sys, json
pub, mp, src, old = (json.load(open(f)) for f in sys.argv[1:5])
num = {int(r['stable_id']): int(r['number']) for r in src}
ops = {int(o['id']): o for o in mp['operations']}
bad = [o['id'] for o in pub['operations'] if o['figure_numbers'] != sorted(num[int(s)] for s in ops[int(o['id'])]['stable_ids'])]
oldops = {int(o['id']): o['figure_numbers'] for o in old['operations']}
print('public atlas operation lists', len(pub['operations']), '| disagreeing with the stable identities:', len(bad),
      '| changed since Revision 19:', sum(1 for o in pub['operations'] if oldops[int(o['id'])] != o['figure_numbers']))
PY

echo; echo "## PDFs, digital editions, lean/"
py - "$RET/pdf/pdf" <<'PY'
import sys, fitz, glob, os, collections
for f in sorted(glob.glob(sys.argv[1] + '/*.pdf')):
    d = fitz.open(f); sz = collections.Counter((round(p.rect.width), round(p.rect.height)) for p in d)
    une = {x[3] for p in d for x in p.get_fonts(full=True) if not x[1] or x[1] == 'n/a'}
    print(os.path.basename(f), d.page_count, 'pages', dict(sz), 'author=%r' % d.metadata.get('author'), 'unembedded fonts', len(une))
PY
run py "$T/inset.py" "$RET/pdf/pdf/AMTO_Revision_20_Complete.pdf" "$RET/pdf/pdf/AMTO_Revision_20_Volume_I.pdf" "$RET/pdf/pdf/AMTO_Revision_20_Volume_II.pdf" "$RET/pdf/pdf/AMTO_Revision_20_Volume_III.pdf"
py - "$RET/digital/digital/A_Mathematical_Theory_of_Opposites_20.epub" "$RET/digital/digital/A_Mathematical_Theory_of_Opposites_20.html" <<'PY'
import sys, zipfile, re
z = zipfile.ZipFile(sys.argv[1]); n = z.namelist()
print('EPUB: first entry', n[0], '| mimetype', z.read('mimetype').decode(), '| zip test', z.testzip())
x = ''.join(z.read(k).decode('utf-8', 'replace') for k in n if k.endswith(('.xhtml', '.html')))
for lab, t in (('EPUB', x), ('HTML', open(sys.argv[2], encoding='utf-8').read())):
    plain = re.sub(r'<annotation.*?</annotation>', '', t, flags=re.S)
    print(lab, '| formulas', t.count('<math'), '| images', len(re.findall(r'<img ', t)), '| raw TeX in text',
          len(re.findall(r'\\\(|\\emph\{|\\L\{\}', plain)), '| figures', len(set(re.findall(r'Figure (\d+)\.', t))))
PY
run diff -r -q -x .gitignore "$RET/source/lean" "$LEAN" && echo "lean/ identical"
