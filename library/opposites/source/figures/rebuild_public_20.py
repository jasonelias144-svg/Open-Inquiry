#!/usr/bin/env python3
"""Rebuild Revision 20 public plates from stable source IDs and the current concordance."""
from pathlib import Path
import re,csv,subprocess,concurrent.futures,fitz,json,argparse
from reference_titles_20 import canonicalize,canonical_titles
R=Path(__file__).resolve().parent;ROOT=R.parent
parser=argparse.ArgumentParser()
parser.add_argument('--selected',default='',help='Comma-separated stable source IDs to recompile; default all.')
parser.add_argument('--skip-pilot',action='store_true',help='Retain the existing pilot asset during isolated group iterations.')
args=parser.parse_args()
titles=canonical_titles()
# Reading order is frozen in the current edition's concordance, independent of predecessor binaries.
with (R/'reading_order_concordance_08.csv').open(newline='') as h:
 rows=sorted(csv.DictReader(h),key=lambda x:int(x['reader_figure']))
seq=[int(x['stable_source_id']) for x in rows]
assert len(seq)==116,len(seq)
assert len(set(seq))==116
assert [int(x['reader_figure']) for x in rows] == list(range(1,117))
mapnum={stable:reader for reader,stable in enumerate(seq,1)}
# Correct nonexistent references 9 and 10 by directing the reader to the actual chapters.
def relabel(txt):
 txt=canonicalize(txt,titles)
 txt=txt.replace('A THEORY OF OPPOSITES','A MATHEMATICAL THEORY OF OPPOSITES')
 txt=re.sub(r'(\\figurehead\{)(\d+)(\})',lambda m:m.group(1)+str(mapnum[int(m.group(2))])+m.group(3),txt)
 txt=re.sub(r'(\\fhead\{)(\d+)(\})',lambda m:m.group(1)+str(mapnum[int(m.group(2))])+m.group(3),txt)
 txt=re.sub(r'(\\fhead\{\d+\}\{)(25\.4|53\.7)(\})',lambda m:m.group(1)+m.group(2).split('.')[0]+m.group(3),txt)
 txt=re.sub(r'(?i)\bFIGURE\s+0?(\d{1,3})\b',lambda m:(f'FIGURE {mapnum[int(m.group(1))]}' if int(m.group(1)) in mapnum else ('CHAPTER 108' if int(m.group(1))==9 else 'CHAPTER 127' if int(m.group(1))==10 else m.group(0))),txt)
 return txt
work=R/'groups_print';work.mkdir(exist_ok=True)
source_groups=sorted((R/'groups').glob('TOO_monochrome_figures_*.tex'),key=lambda p:int(re.search(r'figures_(\d+)',p.name).group(1)))
for p in source_groups:(work/p.name).write_text(relabel(p.read_text()))
if not args.skip_pilot:
 pilot=relabel((R/'pilot_redraw_1-4.tex').read_text());(R/'pilot_redraw_public_08.tex').write_text(pilot)
 # Keep the pilot print source beside the other print sources for the xref audit.
 (work/'pilot_redraw_public_08.tex').write_text(pilot.replace('style/too_figure_style.tex','../style/too_figure_style.tex'))
# Compile groups from versioned print copies, using same style as original source.
build=R/'build_public';build.mkdir(exist_ok=True)
def compile_one(p):
 cmd=['pdflatex','-halt-on-error','-interaction=nonstopmode','-output-directory=../build_public',p.name]
 r=subprocess.run(cmd,cwd=work,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=130)
 if r.returncode:raise RuntimeError((p.name,r.stdout.decode(errors='replace')[-2000:]))
 return build/p.with_suffix('.pdf').name
selected=source_groups
if args.selected:
 wanted={int(x) for x in args.selected.split(',')}
 selected=[p for p in source_groups if set(range(int(p.name.split('_')[-1].split('-')[0]),int(p.name.split('_')[-1].split('-')[1].split('.')[0])+1))&wanted]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:list(ex.map(compile_one,[work/p.name for p in selected]))
outputs=[build/p.with_suffix('.pdf').name for p in source_groups]
# Compile pilot from figures directory because its input style path differs.
if not args.skip_pilot:
 r=subprocess.run(['pdflatex','-halt-on-error','-interaction=nonstopmode','-output-directory=build_public','pilot_redraw_public_08.tex'],cwd=R,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=150)
 if r.returncode:raise RuntimeError('pilot failed '+r.stdout.decode(errors='replace')[-2500:])
asset=ROOT/'assets';dst=fitz.open()
for p in outputs:
 d=fitz.open(p);assert len(d)==4;dst.insert_pdf(d)
assert len(dst)==112
nf=asset/'TOO_numbered_figures_public_08.pdf';dst.save(nf,garbage=4,deflate=True)
pd=fitz.open(build/'pilot_redraw_public_08.pdf');assert len(pd)==4
pf=asset/'TOO_pilot_figures_public_08.pdf'
if not args.skip_pilot:pd.save(pf,garbage=4,deflate=True)
rows=[]
for stable in seq:
 if stable<13:chapter={1:'12',2:'25',3:'53',4:'125'}[stable];src='pilot_redraw_1-4.tex';p=stable
 else:
  g=13+4*((stable-13)//4);src=f'TOO_monochrome_figures_{g}-{g+3}.tex';p=(stable-13)%4+1
 rows.append({'reader_figure':mapnum[stable],'stable_source_id':stable,'source_file':src,'source_page':p,'source_chapter':'see source header'})
with (R/'reading_order_concordance_08.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(R/'public_build_manifest_08.json').write_text(json.dumps({'reading_order':seq,'reader_map':mapnum,'total':len(seq),'figure_groups':len(outputs),'pilot_count':4},indent=2))
# Traceable extraction and zero missing references of known stable IDs.
for st in seq:
 doc=pd if st<13 else dst
 p=st-1 if st<13 else st-13
 assert f'FIGURE {mapnum[st]}' in doc[p].get_text(),(st,mapnum[st],doc[p].get_text()[:150])
print('Compiled 116 public-numbered plates; source names remain stable. First 20:',seq[:20])
