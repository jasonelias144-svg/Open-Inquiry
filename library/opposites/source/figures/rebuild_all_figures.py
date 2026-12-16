#!/usr/bin/env python3
"""Build all numbered vector plates from their recovered LaTeX source groups.
Usage: python figures/rebuild_all_figures.py --jobs 4
"""
from pathlib import Path
import sys,subprocess,concurrent.futures,json,re,hashlib,fitz,argparse
R=Path(__file__).resolve().parent
P=argparse.ArgumentParser();P.add_argument('--jobs',type=int,default=4);P.add_argument('--selected',default='');args=P.parse_args()
sources=sorted((R/'groups').glob('TOO_monochrome_figures_*.tex'), key=lambda p:int(re.search(r'figures_(\d+)',p.name).group(1)))
if args.selected:
 wanted=set(int(x) for x in args.selected.split(','))
 sources=[p for p in sources if set(range(int(p.name.split('_')[-1].split('-')[0]),int(p.name.split('_')[-1].split('-')[1].split('.')[0])+1))&wanted]
(R/'build').mkdir(exist_ok=True)
def compile(p):
 cmd=['pdflatex','-halt-on-error','-interaction=nonstopmode','-output-directory=../build',p.name]
 r=subprocess.run(cmd,cwd=R/'groups',stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=100)
 if r.returncode:return p.name,False,r.stdout.decode(errors='replace')[-3500:]
 q=R/'build'/p.with_suffix('.pdf').name
 d=fitz.open(q)
 if len(d)!=4:return p.name,False,f'Expected 4 pages, found {len(d)}'
 if any(len(x.get_text().strip())<150 for x in d):return p.name,False,'Text extraction unexpectedly sparse'
 return p.name,True,str(q)
with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
 results=list(pool.map(compile,sources))
for name,ok,msg in results:print('PASS' if ok else 'FAIL',name,msg if not ok else '')
(R/'build'/'compile_report.json').write_text(json.dumps([dict(name=n,pass_build=o,details=m) for n,o,m in results],indent=2))
if not all(v for _,v,_ in results):sys.exit(1)
