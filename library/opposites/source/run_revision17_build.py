#!/usr/bin/env python3
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import subprocess,time,sys
R=Path(__file__).resolve().parent
B=R/'build'
B.joinpath('assets').symlink_to('../assets') if not B.joinpath('assets').exists() else None

def build_pdf(name, passes=3, phase='initial'):
    start=time.time()
    md=f'build/{name}.md'
    extra=[]
    if name=='Complete_Master': md='build/Complete_Master_math.md';extra=['--template=too_latex_template.tex']
    cmd=['pandoc',md,'-f','markdown+raw_tex+tex_math_single_backslash+autolink_bare_uris', '-t','latex','-s','--number-sections',*extra,'-V','documentclass=book','-V','classoption=twoside,openany','-V','fontsize=11pt', '-V','geometry:paperwidth=8.5in','-V','geometry:paperheight=11in','-V','geometry:inner=1.20in','-V','geometry:outer=0.88in','-V','geometry:top=0.95in','-V','geometry:bottom=0.94in','--include-in-header=build/header.tex','-o',f'build/{name}.tex']
    subprocess.run(cmd,cwd=R,check=True,stdout=subprocess.DEVNULL)
    subprocess.run(['python', 'typeset_adjustments_15.py',f'build/{name}.tex'],cwd=R,check=True,stdout=subprocess.DEVNULL)
    for i in range(1,passes+1):
        log=R/f'typeset_{name}_{phase}pass{i}.log'
        with log.open('w') as f:
            p=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error',f'{name}.tex'],cwd=B,stdout=f,stderr=subprocess.STDOUT)
        if p.returncode: raise RuntimeError(f'{name} {phase} pass{i}: failed, see {log}, '+log.read_text(errors='replace')[-550:])
    print(f'BUILT {name} {phase} {passes} passes in {time.time()-start:.1f}s',flush=True)
    return name

def batched(names,phase):
    with ThreadPoolExecutor(max_workers=2) as ex:
        futs={ex.submit(build_pdf,n,3,phase):n for n in names}
        for f in as_completed(futs): f.result()

if __name__=='__main__':
  try:
    print('START initial',flush=True)
    batched(['Volume_I','Volume_II','Volume_III','Complete_Master'],'initial')
    print('SYNCING PAGE LOCATORS',flush=True)
    subprocess.run(['python','synchronize_atlas_pages_15.py'],cwd=R,check=True)
    subprocess.run(['python','TOO_retypeset_pipeline_15.py'],cwd=R,check=True,stdout=subprocess.DEVNULL)
    subprocess.run(['python','generate_machine_exports_15.py'],cwd=R,check=True,stdout=subprocess.DEVNULL)
    print('REBUILDING page-overlay-dependent editions',flush=True)
    batched(['Volume_III','Complete_Master'],'final')
    # The two unaffected volumes' initial last pass is their final pass.
    # Keep uniform last-pass console names for the PDF audit and handoff.
    import shutil
    for n in ('Volume_I','Volume_II'):
        shutil.copy2(R/f'typeset_{n}_initialpass3.log',R/f'typeset_{n}_finalpass3.log')
    shutil.copy2(R/'typeset_Complete_Master_finalpass3.log',R/'typeset_Complete_finalpass3.log')
    print('BUILDS FINISHED',flush=True)
  except Exception as e:
    print('FAILED',e,flush=True)
    raise
