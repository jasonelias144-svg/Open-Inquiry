"""Revision 18: scan the printed figure sources' mathematics (figures/groups_print/*.tex and the pilot file) for
plain vector letters in chapters whose displays set them bold, set braces that print as nothing, and ( ) scripts."""
import re,sys,glob,os,collections,importlib.util
R=sys.argv[1]; M=open(sys.argv[2],encoding='utf-8').read().split('\n')
# bold letters by chapter, from Master 18
chap_of=[];c=None
for l in M:
    m=re.match(r'^CHAPTER (\d+)$',l)
    if m:c=m.group(1)
    if re.match(r'^APPENDIX [A-Z]$',l):c=l.split()[1]
    chap_of.append(c)
brx=re.compile(r'\\(mathbf|boldsymbol|mathsf)\s*(\{\\?[A-Za-z]+\}|\\[A-Za-z]+|[A-Za-z])')
bold=collections.defaultdict(set)
for i,l in enumerate(M):
    for m in brx.finditer(l): bold[chap_of[i]].add(m.group(2).strip('{}'))
files=sorted(glob.glob(R+'/figures/groups_print/*.tex'))+[R+'/figures/pilot_redraw_public_08.tex']
mathrx=re.compile(r'(?<!\\)\$(.+?)(?<!\\)\$|\\\((.+?)\\\)')
out=[]
for f in files:
    fig='?';ch='?'
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        m=re.search(r'\\figurehead\{(\d+)\}\{([0-9A-M]+)\}',l)
        if m: fig,ch=m.group(1),m.group(2)
        for mm in mathrx.finditer(l):
            t=mm.group(1) or mm.group(2)
            core=brx.sub(' ',t)
            core=re.sub(r'\\(?:text|mathrm|operatorname|mathbb)\{[^}]*\}',' ',core)
            core=re.sub(r'[_^](\{[^}]*\}|\\?[A-Za-z0-9])',' ',core)
            hits=[x for x in bold.get(ch,()) if re.search((r'(?<![A-Za-z\\])'+x+r'(?![A-Za-z])') if not x.startswith('\\') else re.escape(x)+r'(?![A-Za-z])',core)]
            if hits: out.append(('V',os.path.basename(f),i,fig,ch,''.join(sorted(hits)),t))
            if re.search(r'[A-Za-z0-9}]\^\(|[A-Za-z0-9}]_\(',t): out.append(('S',os.path.basename(f),i,fig,ch,'',t))
            if re.search(r'(?:=|\\to|\\in|^|\(|,)\s*\{(?!\\)[^{}]*(?::|,)[^{}]*\}',t) and '\\{' not in t: out.append(('B',os.path.basename(f),i,fig,ch,'',t))
for o in out: print('\t'.join(map(str,o)))
print(collections.Counter(o[0] for o in out),file=sys.stderr)
