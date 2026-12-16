#!/usr/bin/env python3
"""Candidate box collisions in PDF figure pages (legacy plots can have math subscript overlaps).
Reports every finding; does not claim that word overlap alone proves a layout failure.
"""
import fitz,json,csv,re
from pathlib import Path
R=Path(__file__).resolve().parent;ROOT=R.parent
asset=ROOT/'assets/TOO_numbered_figures_public_08.pdf';pilot=ROOT/'assets/TOO_pilot_figures_public_08.pdf'
docs=[(d,fitz.open(p)) for d,p in [('group',asset),('pilot',pilot)]]
results=[];outside=[];collisions=[]
for kind,doc in docs:
 for idx,p in enumerate(doc):
  words=p.get_text('words')
  pubm=re.search(r'FIGURE\s+(\d+)',p.get_text())
  pub=int(pubm.group(1)) if pubm else -1
  stable=idx+13 if kind=='group' else idx+1
  out=0;ov=0;sam=[]
  for i,(x0,y0,x1,y1,tx,*_) in enumerate(words):
   if x0<36 or y0<36 or x1>p.rect.width-36 or y1>p.rect.height-36:
    out+=1;outside.append({'stable':stable,'public':pub,'text':tx,'bbox':[x0,y0,x1,y1]})
   area=max(0,(x1-x0)*(y1-y0))
   if not area:continue
   for xx0,yy0,xx1,yy1,tt,*_ in words[i+1:]:
    aa=max(0,min(x1,xx1)-max(x0,xx0))*max(0,min(y1,yy1)-max(y0,yy0))
    b=max(0,(xx1-xx0)*(yy1-yy0))
    if aa>8 and b and aa/min(area,b)>.27:
     ov+=1
     if len(sam)<5:sam.append([tx,tt,round(aa,1)])
  results.append({'stable_no':stable,'printed_no':pub,'words':len(words),'candidate_word_collisions':ov,'words_inside_0.5in':len(words)-out,'words_in_safety_area':out,'examples':sam})
(R/'label_collision_audit_08.json').write_text(json.dumps({'pages':len(results),'candidate_collisions':sum(x['candidate_word_collisions'] for x in results),'pages_with_candidates':sum(x['candidate_word_collisions']>0 for x in results),'out_of_0.5inch':len(outside),'outside':outside,'results':results},indent=2))
with (R/'label_collision_audit_08.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['stable_no','printed_no','words','candidate_word_collisions','words_in_safety_area']);w.writeheader();w.writerows({k:v for k,v in r.items() if k in w.fieldnames} for r in results)
print('figure pages',len(results),'candidate collisions',sum(x['candidate_word_collisions'] for x in results),'page candidates',sum(x['candidate_word_collisions']>0 for x in results),'out-of-margin',len(outside))
for r in results:
 if r['stable_no'] in [86,69,66,80,81,88,77,105,49,55,32,22,108,67]:print(r['stable_no'],r['candidate_word_collisions'],r['examples'])
