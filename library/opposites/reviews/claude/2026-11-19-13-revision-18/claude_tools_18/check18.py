"""Claude, Revision 18: checks on Master 18 against Master 17. Written separately from apply18.py.

Usage: python3 -I check18.py MASTER17 MASTER18 REPORT.json EDITS.tsv [EDITS.tsv ...]

1. Nothing changed outside the edits: every line of Master 17 that no edit names is in Master 18 unchanged
   and in order, and each edited line, rebuilt here with difflib from its edits, equals Master 18's line.
2. Vector edits (why starting "V:") change typography only: with bold, sans-serif and hat markup removed,
   the bold zero read as 0, and braces around single symbols dropped, old and new are the same text
   (one listed exception: the set braces in 74.3, also fixed).
3. pandoc reads every formula on every edited line, with no conversion warning.
4. No accent (\\hat, \\dot, \\ddot, \\bar, \\tilde, \\vec, \\widehat) is followed by \\mathbf, \\boldsymbol or
   \\mathsf without braces, anywhere in Master 18.
5. Faults removed everywhere: no set braces written { } that print as nothing (outside a known list of
   intended groupings), no script written ^( or _(, no R_{ab}, no plain R(x)=1/x.
6. Line count unchanged.
Any failure is listed; the exit code is the number of failed checks.
"""
import csv,difflib,json,re,subprocess,sys,tempfile,os
m17p,m18p,rep_p,*edit_files=sys.argv[1:]
A=open(m17p,encoding='utf-8').read().split('\n'); B=open(m18p,encoding='utf-8').read().split('\n')
fails={}
def fail(k,msg): fails.setdefault(k,[]).append(msg)
edits={}
for p in edit_files:
    for r in csv.DictReader(open(p,encoding='utf-8'),delimiter='\t'):
        edits.setdefault(int(r['line']),[]).append((r['old'],r['new'],r['why']))
# 1
if len(A)!=len(B): fail(6,f'line count {len(A)} -> {len(B)}')
for n,(a,b) in enumerate(zip(A,B),1):
    if n not in edits:
        if a!=b: fail(1,f'line {n}: changed without an edit'); 
        continue
    line=a; parts=[]
    for old,new,_ in edits[n]:
        if line.count(old)!=1: fail(1,f'line {n}: old text occurs {line.count(old)} times'); break
        at=line.index(old)
        ops=[o for o in difflib.SequenceMatcher(None,old,new,autojunk=False).get_opcodes() if o[0]!='equal']
        if not ops: continue
        i1=min(o[1] for o in ops); i2=max(o[2] for o in ops); j1=min(o[3] for o in ops); j2=max(o[4] for o in ops)
        parts.append((at+i1,at+i2,new[j1:j2]))
    parts.sort()
    if any(y[0]<x[1] for x,y in zip(parts,parts[1:])): fail(1,f'line {n}: overlapping edits'); continue
    for s,e,rep in reversed(parts): line=line[:s]+rep+line[e:]
    if line!=b: fail(1,f'line {n}: Master 18 differs from the rebuilt line')
# 2
def plain(t):
    t=t.replace('\\widehat','\\hat')
    t=re.sub(r'\\mathbf\s*0','0',t)
    for _ in range(3):
        t=re.sub(r'\\(?:mathbf|boldsymbol|mathsf)\s*\{([^{}]*)\}',r'\1',t)
        t=re.sub(r'\\(?:mathbf|boldsymbol|mathsf)\s*(\\[A-Za-z]+|[A-Za-z0-9])',r'\1',t)
    t=re.sub(r'\{(\\?[A-Za-z0-9]+)\}',r'\1',t)      # {r} -> r, {\mathbf r} already reduced
    return re.sub(r'\s+','',t)
EXC={r'\(C=\{(q_{i},\mathbf r_{i})\}\)'}
nv=0
for n,eds in edits.items():
    for old,new,why in eds:
        if not why.startswith('V'): continue
        nv+=1
        if new in EXC:
            if plain(new).replace('\\{','{').replace('\\}','}')!=plain(old): fail(2,f'line {n}: listed exception changed more than braces')
            continue
        if plain(old)!=plain(new): fail(2,f'line {n}: {old!r} -> {new!r} changes more than typography')
# 3
forms=[]
inl=re.compile(r'\\\((.+?)\\\)')
indisp=False
for n,l in enumerate(B,1):
    if l=='\\[': indisp=True; blk=[]; start=n; continue
    if l=='\\]':
        indisp=False
        if any(k in edits for k in range(start,n+1)): forms.append(('$$'+'\n'.join(blk)+'$$',start))
        continue
    if indisp: blk.append(l); continue
    if n in edits: forms+= [('$'+m.group(1)+'$',n) for m in inl.finditer(l)]
with tempfile.TemporaryDirectory() as d:
    bad=0
    for k,(f,n) in enumerate(forms):
        p=os.path.join(d,'f.md'); open(p,'w').write(f+'\n')
        r=subprocess.run(['pandoc','-f','markdown+tex_math_dollars','-t','html','--mathml',p],capture_output=True,text=True)
        if r.returncode or 'Could not convert' in r.stderr or '[WARNING]' in r.stderr:
            fail(3,f'line {n}: pandoc: {r.stderr.strip()[:120]} :: {f[:80]}')
# 4
acc=re.compile(r'\\(?:hat|dot|ddot|bar|tilde|vec|widehat|widetilde)\s*\\(?:mathbf|boldsymbol|mathsf)')
for n,l in enumerate(B,1):
    if acc.search(l): fail(4,f'line {n}: accent before a style command without braces')
# 5
for n,l in enumerate(B,1):
    if re.search(r'[A-Za-z0-9}\)\]]\^\(|[A-Za-z0-9}]_\(',l) and '\\(' not in re.findall(r'.\^\(|._\(',l)[0]: fail(5,f'line {n}: script written with ( )')
    if 'R_{ab}' in l: fail(5,f'line {n}: R_{{ab}} remains')
def formulas(lines):
    inl=re.compile(r'\\\((.+?)\\\)'); disp=False
    for n,l in enumerate(lines,1):
        if l=='\\[': disp=True; continue
        if l=='\\]': disp=False; continue
        if disp: yield n,l
        else:
            for m in inl.finditer(l): yield n,m.group(1)
for n,f in formulas(B):
    for m in re.finditer(r'(?:=|\\to|\\in|\\setminus|^|\(|,|\s)\{(?!\\)([^{}]*:[^{}]*|\\pm1|0,1|\([^{}]*\))\}',f):
        fail(5,f'line {n}: set braces without backslash in a formula: {m.group(0)[:60]}')
    if re.search(r'(?<![_\\A-Za-z])R\(x\)=1/x',f) and n!=28458: fail(5,f'line {n}: R(x)=1/x remains')
report={'checks_failed':sorted(fails),'failures':fails,'edits':sum(len(v) for v in edits.values()),'edited_lines':len(edits),'vector_edits':nv,'formulas_read_by_pandoc':len(forms),'m18_lines':len(B)}
json.dump(report,open(rep_p,'w'),indent=1)
for k in range(1,7): print(f'check {k}:','ok' if k not in fails else f'FAIL ({len(fails[k])}) '+'; '.join(fails[k][:4]))
print(f"{report['edits']} edits on {report['edited_lines']} lines; {nv} vector edits; {len(forms)} formulas read by pandoc")
sys.exit(len(fails))
