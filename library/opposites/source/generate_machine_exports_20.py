#!/usr/bin/env python3
"""Revision 20 reversible Markdown and lexical audits; no manuscript edits."""
from pathlib import Path
import re,json,csv,collections,hashlib,difflib,statistics,os
R=Path(__file__).resolve().parent
REVISION=int(os.environ.get('AMTO_REVISION','20'))
if REVISION != 20: raise ValueError('generate_machine_exports_20.py requires AMTO_REVISION=20')
for directory in ('text','reports'): (R/directory).mkdir(parents=True,exist_ok=True)
master_path=R/os.environ.get('AMTO_MASTER',f'source/A_Mathematical_Theory_of_Opposites_Master_{REVISION}.txt')
master_bytes=master_path.read_bytes();master=master_bytes.decode('utf-8')
if os.environ.get('AMTO_MASTER_SHA256') and hashlib.sha256(master_bytes).hexdigest()!=os.environ['AMTO_MASTER_SHA256']:
 raise ValueError('Selected master SHA-256 does not match AMTO_MASTER_SHA256')
if REVISION>=19:
 from layout_revision20 import read_figure_sections
 FIGURE_SECTIONS=read_figure_sections()
figs=json.loads((R/'atlas/source_figures_15.json').read_text())
figs.sort(key=lambda x:x['number'])
if [z['number'] for z in figs] != list(range(1,117)):
 raise ValueError('Figure records must contain exactly figures 1 through 116')
for z in figs:
 for field in ('title','opening','reading','scope'):
  if re.search(r'\\(?:emph\b|L\{\})',z[field]):
   raise ValueError(('Raw prose TeX remains in synchronized figure records',z['number'],field))
ops=json.loads((R/'atlas/figure_mapping_15.json').read_text())['operations']
# Full exact-location figure insertion: no master line reworded.
lines=master.splitlines(keepends=True);positions={}
for i,s in enumerate(lines):
 match=re.match(r'^CHAPTER (\d+)\s*$',s)
 if match:positions[('ch',int(match.group(1)))]=i
 match=re.match(r'^APPENDIX ([A-M])\s*$',s)
 if match:positions[('app',match.group(1))]=i
keys=sorted(positions.items(),key=lambda x:x[1]);ends={k:(keys[i+1][1] if i+1<len(keys) else len(lines)) for i,(k,_) in enumerate(keys)}
insert=collections.defaultdict(list)
for z in figs:
 ch=z['chapter'];m=re.match(r'^(\d+)(?:\.(\d+))?',ch)
 if REVISION>=19:
  row=FIGURE_SECTIONS[z['number']];chapter=row['chapter_or_appendix'];section=row['section']
  key=('ch',int(chapter)) if chapter.isdigit() else ('app',chapter)
  prefix=chapter+'.'+str(section)+' '
  matches=[k for k in range(positions[key],ends[key]) if lines[k].startswith(prefix)]
  if len(matches)!=1:raise ValueError(('Explicit figure section missing or repeated',z['number'],prefix,matches))
  k=matches[0]
  pos=next((j for j in range(k+1,ends[key]) if re.match(r'^'+re.escape(chapter)+r'\.\d+\s',lines[j]) or re.match(r'^(?:PART [IVX]+|REFERENCE APPENDICES)\b',lines[j])),ends[key])
 elif m:
  key=('ch',int(m.group(1)))
  if key not in ends:raise ValueError((z['number'],ch))
  pos=ends[key]
  if m.group(2):
   prefix=ch+' '
   for k in range(positions[key],ends[key]):
    if lines[k].startswith(prefix):
     nxt=next((j for j in range(k+1,ends[key]) if re.match(r'^'+re.escape(m.group(1))+r'\.\d+\s',lines[j])),ends[key])
     pos=nxt;break
 else:
  key=('app',ch[:1]);pos=ends[key]
 ops_names=[x['name'] for x in ops if str(x['id']) in z['operations']]
 block=(f"<!-- FIGURE_INSERT_BEGIN {z['number']} -->\n"
        f"### Figure {z['number']}. {z['title']}\n\n"
        f"{z['opening']}\n\n"
        f"**Reading the figure.** {z['reading']}\n\n"
        f"**Scope.** {z['scope']}\n\n"
        f"[Drawing: see Figure {z['number']} in the PDF.]\n\n"
        f"<!-- FIGURE_INSERT_END {z['number']} -->\n")
 insert[pos].append(block)
# Keep original exact bytes for direct master comparison.
origin=master
withfig=''.join((''.join(insert.get(i,[]))+line) for i,line in enumerate(lines))+''.join(insert.get(len(lines),[]))
sha=hashlib.sha256(master_bytes).hexdigest();notefile=R/os.environ.get('AMTO_MACHINE_NOTE','machine_note_template_20.md')
note=notefile.read_text().replace('{{EDITION}}','the complete edition').replace('{{PARTS}}','Parts I--XII').replace('{{COVERAGE}}','Chapters 1--132 and Appendices A--M').replace('{{MASTER_SHA256}}',sha)
# The shared note template retains its PDF layout. In the reversible digital
# export, represent those same words as Markdown so HTML readers do not drop them.
filename_block = r'''\begin{center}
\parbox[c][28pt][c]{\textwidth}{\centering\footnotesize\sffamily
Master file:\par
\mbox{ {{MASTER_FILENAME_TEX}} }\par}
\end{center}'''
if filename_block not in note:
 raise ValueError('Unexpected machine note filename layout')
note=note.replace(filename_block,'Master file: `'+master_path.name+'`')
note=note.replace(r'\begin{center}\texttt{\scriptsize '+sha+r'}\end{center}','`'+sha+'`')
if '{{' in note or '\\begin{center}' in note:
 raise ValueError('Unresolved machine note placeholders or PDF layout')
md='SPDX-License-Identifier: CC0-1.0\n'+'<!-- MACHINE_NOTE_BEGIN -->\n'+note.removeprefix('SPDX-License-Identifier: CC0-1.0\n')+'\n<!-- MACHINE_NOTE_END -->\n\n'+withfig
(R/f'text/A_Mathematical_Theory_of_Opposites_{REVISION}.md').write_text(md)
# Independent reversible check; note removal and figure removal leaves original exact content.
stripped=re.sub(r'\ASPDX-License-Identifier: CC0-1.0\n<!-- MACHINE_NOTE_BEGIN -->.*?<!-- MACHINE_NOTE_END -->\n\n','',md,flags=re.S)
stripped=re.sub(r'<!-- FIGURE_INSERT_BEGIN \d+ -->\n.*?<!-- FIGURE_INSERT_END \d+ -->\n','',stripped,flags=re.S)
assert stripped==origin,(len(stripped),len(origin))
assert len(re.findall(r'<!-- FIGURE_INSERT_BEGIN \d+ -->',md))==116
(R/f'reports/MACHINE_TEXT_CHECK_{REVISION}.json').write_text(json.dumps({'version':REVISION,**({'master_file':master_path.name} if REVISION>=19 else {}),'contains_full_master_in_exact_character_order':stripped==origin,'master_sha256':sha,'recovered_master_sha256':hashlib.sha256(stripped.encode()).hexdigest(),'embedded_figures':116,'figure_blocks_from_source':all(z['source_verbatim'] for z in figs),'has_appendix_L':('APPENDIX L' in md),'has_appendix_M':('APPENDIX M' in md)},indent=2))
# Claim labels audit: occurrences and three source lines, with explicit heuristic distinctions.
ls=master.splitlines()
patterns={
'Definition':r'\bDefinition\b', 'Result':r'\bResult\b','Example':r'\bExample\b', 'Remark':r'\bRemark\b', 'Interpretation':r'\bInterpretation\b',
'Statement and conditions:':r'Statement and conditions:', 'Location:':r'(?m)^\*?Location:',
'EX-identifier':r'\bEX\d\d\b', 'R-identifier':r'\bR\d{1,2}\b',
'G-status':r'\b(?:RES|EMP|APP|INT|DEF|MOD|PRO)\b',
'Proof':r'\bProof\b','Proposition':r'\bProposition\b','Lemma':r'\bLemma\b',
'Counterexample':r'\bCounterexample\b','Source note':r'(?m)^SOURCE NOTE$',
}
with (R/f'reports/CLAIM_LABELS_{REVISION}.tsv').open('w',newline='') as h:
 h.write('SPDX-License-Identifier: CC0-1.0\n');w=csv.writer(h,delimiter='\t');w.writerow(['label','occurrences','first_three_lines','examples'])
 for name,pattern in patterns.items():
  rg=re.compile(pattern,re.I);found=[];count=0
  for n,l in enumerate(ls,1):
   mm=list(rg.finditer(l));count+=len(mm)
   if mm and len(found)<3:found.append((n,l.strip()[:160]))
  w.writerow([name,count,','.join(str(n) for n,_ in found),' || '.join(z for _,z in found)])
 # Explicitly label heuristic as sample, not a comprehensive logical parse.
 w.writerow(['UNLABELED_RESULT_SAMPLE_BEGIN',20,'','Heuristic selection, not verified classifications'])
 sample=[]
 for i,l in enumerate(ls,1):
  if len(l)<45 or len(l)>700 or any(l.startswith(p) for p in ('|','SOURCE NOTE','APPENDIX','CHAPTER','[')):continue
  if re.search(r'\b(?:therefore|it follows|we obtain|this establishes|thus|hence)\b',l,re.I) and not re.search(r'^(?:Result|Remark|Interpretation|Definition|Proposition|Example|Proof)[:\s]',l,re.I):
   sample.append((i,l.strip()[:220]))
  if len(sample)==20:break
 for n,excerpt in sample:w.writerow(['UNLABELED_RESULT_SAMPLE',1,n,excerpt])
(R/f'reports/CLAIM_LABELS_{REVISION}_NOTE.md').write_text('SPDX-License-Identifier: CC0-1.0\n\nThis is a lexical audit, not an evaluation of truth. Definition and DEF denote definitional status when used as labels; Result and RES generally denote a deduced claim; Example and the EX identifiers name worked constructions or cases. Interpretation/INT, empirical/EMP, and application/APP name different kinds of support. Remark, Location and Source note are locators or discourse roles rather than synonyms for a proved result. Appendix G defines the status distinctions used in the book. The twenty unlabelled candidates were chosen by conclusion-verb heuristics and require editorial adjudication before any relabelling.\n')
# Glossary entries, terms and candidate alternatives derived from explicit glossary wording and occurrences.
start=next(i for i,s in enumerate(ls) if s=='APPENDIX I')
end=next(i for i,s in enumerate(ls) if s=='APPENDIX J')
gloss=ls[start:end]
entries=[]
for idx,line in enumerate(gloss):
 m=re.match(r'^(?:\*\*)?([A-Z][A-Za-z0-9 /()\-]+?)(?:\*\*)?\s+—\s+(.+)$',line)
 if m:entries.append((m.group(1).strip(),m.group(2).strip(),start+idx+1))
# Common alternative phrasing must be explicitly supported by text rather than dictionary guessing.
manual={
 'Carrier':['admitted collection','universe of discourse','active collection'],
 'Complement':['set complement','orthocomplement'],
 'Converse':['relational converse','reversed relation'],
 'Configuration':['arrangement','system configuration'],
 'Opposition':['opposed relation','contrast'],
 'Involution':['self-undoing operation','involutive map'],
 'Aggregation':['coarse-graining','coarsening'],
 'Constraint':['admissibility condition','restriction'],
 'Example':['worked example','constructed case'],
 'Attraction':['approach to a set','attracting orbit'],
 'Fixed point':['fixed state','fixed value'],
 'Representation':['report','encoding'],
 'Scope':['admitted scope','conditions of application'],
 'Inverse':['inverse map','inverse function','reciprocal'],
 'Witness':['counterexample','realization'],
 'Observation':['measurement','observable'],
 'Stability':['Lyapunov stability','stable equilibrium']
}
if len(entries) != 119: raise ValueError(('Expected 119 glossary headwords',len(entries)))
fullnorm='\n'.join(ls)
with (R/f'reports/TERMS_{REVISION}.tsv').open('w',newline='') as h:
 h.write('SPDX-License-Identifier: CC0-1.0\n');w=csv.writer(h,delimiter='\t');w.writerow(['glossary_term','candidate_alternative','count_exact_phrase','first_three_lines','glossary_line','evidence_type','caution'])
 for term,definition,line_no in entries:
  # Extract textual alternatives when explicitly paired with 'also called' and 'or' in entry.
  auto=re.findall(r'\b(?:also called|also known as|or termed|or called)\s+([A-Za-z][A-Za-z\s-]{3,36})',definition,re.I)
  candidates=list(dict.fromkeys([term]+manual.get(term,[])+[z.strip() for z in auto]))
  for phrase in candidates:
   rg=re.compile(r'(?<![A-Za-z])'+re.escape(phrase)+r'(?![A-Za-z])',re.I)
   hit=[n for n,l in enumerate(ls,1) if rg.search(l)];count=sum(len(rg.findall(l)) for l in ls)
   ev='headword' if phrase==term else ('explicit glossary alias' if phrase in auto else 'editorial candidate; not verified synonym')
   w.writerow([term,phrase,count,','.join(map(str,hit[:3])),line_no,ev,'Meaning equivalence must be checked against definition, sort, and scope' if phrase!=term else ''])
(R/f'reports/TERMS_{REVISION}_NOTE.md').write_text('SPDX-License-Identifier: CC0-1.0\n\nMethod: extracted glossary headwords from Appendix I using the `Term — definition` convention. For each headword, counted its exact, case-insensitive phrase occurrences with word boundaries across the master; recorded up to three matching line numbers. Additional alternatives were taken from explicit `also called` forms, or from a small candidate lexicon based on recurring terms in the work. These candidates are **not** asserted to be interchangeable without editorial review: each alternative must retain the same carrier, intended sense and scope. The master was not changed by this audit.\n')
(R/f'reports/EXPORTS_CHECK_{REVISION}.json').write_text(json.dumps({'glossary_entries':len(entries),'master_characters':len(master),'machine_text_characters':len(md),'figure_blocks':116,'claim_label_categories':len(patterns)},indent=2))
print('Exports complete',len(entries),'glossary terms, 116 machine figures',sha)
