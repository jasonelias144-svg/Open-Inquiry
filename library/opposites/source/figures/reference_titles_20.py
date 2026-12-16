"""Derive printed cross-reference names from the same headers that title the plates."""
from pathlib import Path
import re

FIG=Path(__file__).resolve().parent
def canonical_titles():
    titles={}
    for p in [*(FIG/'groups').glob('TOO_monochrome_figures_*.tex'),FIG/'pilot_redraw_1-4.tex']:
        for n,chapter,title in re.findall(r'\\(?:figurehead|fhead)\{(\d+)\}\{([^}]*)\}\{([^}]*)\}',p.read_text()):
            assert int(n) not in titles,n
            titles[int(n)]=title
    assert len(titles)==116,len(titles)
    return titles

def canonicalize(text,titles=None):
    titles=canonical_titles() if titles is None else titles
    # These historical source IDs were chapter pointers, not numbered figures.
    chapter_refs={9:'CHAPTER 108.5: CONFLICTING INDIVIDUAL MAXIMA NEED A SHARED COMPARISON',
                  10:'CHAPTER 127: TRANSFERRING PATTERNS BETWEEN DOMAINS'}
    def replace(m):
        entries=re.split(r'\\quad\s*/\s*\\quad',m[1]);out=[]
        for entry in entries:
            hit=re.match(r'\s*FIGURE\s+(\d+):.*$',entry,re.S)
            if hit:
                n=int(hit[1])
                value=chapter_refs[n] if n in chapter_refs else f'FIGURE {n}: {titles[n].upper()}'
            else:
                value=entry.strip()
                if value.startswith('APPENDIX K:'):value='APPENDIX K: THE FIVE MODES'
            out.append(r'\xref{'+value+'}')
        return '\n'.join(out)
    return re.sub(r'\\xref\{([^}]*)\}',replace,text)
