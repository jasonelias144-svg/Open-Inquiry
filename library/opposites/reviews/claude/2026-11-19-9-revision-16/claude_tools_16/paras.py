"""Claude, Revision 16: index the chapter paragraphs of Master 15 (start line, end line, section, kind)."""
import re,json,sys
def index(path):
    L=open(path,encoding='utf-8').read().split('\n')
    s=L.index('CHAPTER 1'); e=L.index('APPENDIX A')
    out=[]; sec=None; ch=None; i=s; incode=False
    while i<e:
        if not L[i].strip(): i+=1; continue
        j=i
        if L[i].startswith('```'):
            j=i+1
            while j<e and not L[j].startswith('```'): j+=1
            out.append(dict(a=i+1,b=j+1,sec=sec,kind='code',text='\n'.join(L[i:j+1]))); i=j+1; continue
        if L[i].startswith('\\['):
            while j<e and not L[j].rstrip().endswith('\\]'): j+=1
            out.append(dict(a=i+1,b=j+1,sec=sec,kind='display',text='\n'.join(L[i:j+1]))); i=j+1; continue
        while j+1<e and L[j+1].strip() and not L[j+1].startswith('\\[') and not L[j+1].startswith('```'): j+=1
        t='\n'.join(L[i:j+1])
        m=re.match(r'^CHAPTER (\d+)$',L[i])
        if m: ch=int(m.group(1)); sec=f'{ch}.0'; kind='chapter'
        elif re.match(r'^(\d+)\.(\d+) \S',L[i]) and i==j: sec=L[i].split()[0]; kind='heading'
        elif L[i].startswith('|'): kind='table'
        elif L[i].startswith('PART '): kind='part'
        else: kind='prose'
        out.append(dict(a=i+1,b=j+1,sec=sec,kind=kind,text=t)); i=j+1
    return out
if __name__=='__main__':
    P=index(sys.argv[1]); json.dump(P,open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False)
    from collections import Counter; print(len(P),Counter(p['kind'] for p in P))
