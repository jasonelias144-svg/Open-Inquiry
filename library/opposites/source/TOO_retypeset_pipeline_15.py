#!/usr/bin/env python3
"""Reproducible layout proof for A Mathematical Theory of Opposites, Master 12.
Preserves original manuscript; place complete vector plates at section-end in the chapter.
Note: editorial/verbatim source notes require final publication review.
"""
from pathlib import Path
import re, collections, subprocess, json, fitz, sys, os
ROOT=Path(__file__).resolve().parent
REVISION=int(os.environ.get('AMTO_REVISION','20'))
SRC=ROOT/os.environ.get('AMTO_MASTER',f'source/A_Mathematical_Theory_of_Opposites_Master_{REVISION}.txt')
OUT=ROOT/os.environ.get('AMTO_BUILD_DIR','build')
OUT.mkdir(parents=True,exist_ok=True)
PLATES=ROOT/'assets/TOO_numbered_figures_public_08.pdf'
PILOT=ROOT/'assets/TOO_pilot_figures_public_08.pdf'
text=SRC.read_text(encoding='utf-8')
master_sha=__import__('hashlib').sha256(SRC.read_bytes()).hexdigest()
if os.environ.get('AMTO_MASTER_SHA256') and master_sha!=os.environ['AMTO_MASTER_SHA256']:
 raise ValueError('Selected master SHA-256 does not match AMTO_MASTER_SHA256')
AFTERWORD=text.split('\nHow this book was made\n',1)[1].strip()
text=text[text.index('\nINTRODUCTION\n')+1:].split('\nHow this book was made\n',1)[0]
PART_INTROS={};APPENDIX_INTRO='';FIGURE_SECTIONS={};STABLE_TO_READER={};PLACEMENT_RECORDS={}
if REVISION>=19:
 if REVISION>=20:
  import layout_revision20 as layout19
 else:
  import layout_revision19 as layout19
 text,PART_INTROS,APPENDIX_INTRO=layout19.separate_frontmatter(text)
 FIGURE_SECTIONS=layout19.read_figure_sections();STABLE_TO_READER=layout19.reading_order()
# PDF figure register by exact embedded chapter tags; early pilot PDF has cover page.
figures=collections.defaultdict(list)
for pagenum,p in enumerate(fitz.open(PLATES),1):
 number=pagenum+12
 info=p.get_text()[:600].replace('\n',' ')
 cm=re.search(r'CHAPTER\s+(\d+)(?:\.(\d+))?',info,re.I)
 am=re.search(r'APPENDIX\s+([A-M])',info,re.I)
 target=('ch',int(cm.group(1))) if cm else ('app',am.group(1)) if am else None
 if not target: raise ValueError((number,info[:200]))
 # Use compiled vector figure pages; page 55 was regenerated from source for Figure 67.
 figures[target].append({'no':number,'path':'assets/'+PLATES.name,'page':pagenum,'title':info.split('CHAPTER',1)[-1][:80]})
for i,p in enumerate(fitz.open(PILOT)):
 info=p.get_text()[:250].replace('\n',' ')
 fm=re.search(r'Figure\s+(\d+)\s*[/•-]\s*Chapter\s+(\d+)(?:\.(\d+))?',info,re.I)
 if not fm: raise ValueError(info)
 no=i+1; ch=int(fm.group(2)); section=int(fm.group(3)) if fm.group(3) else None
 figures[('ch',ch)].append({'no':no,'path':'assets/'+PILOT.name,'page':i+1,'section':section,'title':info[:120]})
# Split by original heading locations (NOT page counts or words).
chap_re=re.compile(r'^CHAPTER (\d+)\s*$',re.M)
app_re=re.compile(r'^APPENDIX ([A-M])\s*$',re.M)
positions=[]
for m in chap_re.finditer(text): positions.append((m.start(), 'ch', int(m.group(1))))
for m in app_re.finditer(text): positions.append((m.start(), 'app', m.group(1)))
positions.sort()
intro=text[:positions[0][0]]
chunks={}
for i,(pos,kind,ind) in enumerate(positions):
 end=positions[i+1][0] if i+1<len(positions) else len(text)
 chunks[(kind,ind)]=text[pos:end]
assert len([x for x in chunks if x[0]=='ch'])==132 and len([x for x in chunks if x[0]=='app'])==13
# Physical atlas page references are a generated typesetting overlay.
# Master 15 is left byte-identical to Claude's approved patch.
locator_path=ROOT/f'reports/FIGURE_PAGE_LOCATORS_{REVISION}.json'
if locator_path.exists():
    page_lookup={int(k):int(v) for k,v in json.loads(locator_path.read_text())['physical_pages'].items()}
    assert set(page_lookup)==set(range(1,117))
    atlas_lines=chunks[('app','L')].splitlines(keepends=True)
    seen_by_family=set(); seen_register=set()
    new_atlas=[]
    for line in atlas_lines:
        m=re.match(r'^(Figure (\d+)\. .*?\. (?:Chapter|Appendix) [A-Z0-9., ]+, page )(\d+)(\.\s*)$',line)
        if m:
            num=int(m.group(2));line=m.group(1)+str(page_lookup[num])+m.group(4);seen_by_family.add(num)
        m2=re.match(r'^(\| (\d+) \| .* \| )(\d+)( \|\s*)$',line)
        if m2:
            num=int(m2.group(2));line=m2.group(1)+str(page_lookup[num])+m2.group(4);seen_register.add(num)
        new_atlas.append(line)
    assert seen_by_family==set(range(1,117)),('atlas family',sorted(set(range(1,117))-seen_by_family))
    assert seen_register==set(range(1,117)),('atlas register',sorted(set(range(1,117))-seen_register))
    chunks[('app','L')]=''.join(new_atlas)
parts={1:'THE FIELD OF OPPOSITION',2:'A LANGUAGE FOR RELATIONS',3:'TRANSFORMATION AND INVARIANCE',4:'CONFIGURATIONS, NETWORKS, AND WHOLES',5:'REPRESENTATION, INFORMATION, AND MEMORY',6:'CHANGE AND DYNAMIC BALANCE',7:'LOGIC AND COMPUTATION',8:'FORCE, FLOW, AND RESONANCE',9:'THE ARTS OF CHANGE',10:'CHOICE, VALUE, AND ETHICAL LIFE',11:'COMPOSITION AND GENERATION',12:'A LIVING METHOD OF INQUIRY'}
starts={1:1,2:10,3:21,4:31,5:40,6:50,7:62,8:74,9:86,10:100,11:111,12:121}
part_for_ch={ch:p for p,start in starts.items() for ch in range(start, (starts.get(p+1,133) if p<12 else 133))}
volume={'I':(1,49),'II':(50,99),'III':(100,132)}
# Match embedded vector plate to chapter's most relevant subsection, with deterministic rule.
def target_section(ch,content,f):
 if REVISION>=19:
  reader=STABLE_TO_READER[f['no']];row=FIGURE_SECTIONS[reader]
  if str(ch)!=row['chapter_or_appendix']:raise ValueError(('Plate chapter differs from explicit table',reader,ch,row))
  section=row['section']
  if not re.search(r'^'+re.escape(str(ch))+r'\.'+str(section)+r'\s',content,re.M):
   raise ValueError(('Explicit target section is absent',reader,ch,section))
  return section
 if f.get('section') is not None:return f['section']
 # Explicit paragraph section citation in title/caption takes precedence, if present.
 t=f['title'].lower()
 sec=list(re.finditer(r'^'+re.escape(str(ch))+r'\.(\d+)\s+([^\n]+)$',content,re.M))
 if not sec:return None
 terms=set(re.findall(r'[a-z]{4,}',t))-{ 'figure','chapter','theory','opposites','where','does','what','same','different','from','with','into','when','versus','under','more','than','some','another'}
 best=(0,int(sec[0].group(1)))
 for s in sec:
  heading_terms=set(re.findall(r'[a-z]{4,}',s.group(2).lower()))
  score=len(terms&heading_terms)
  if score>best[0]: best=(score,int(s.group(1)))
 return best[1]
# Source mathematics is marked explicitly in Editorial Text Master 02.
# No heuristics or content mutations are permitted during typesetting.

def render_chunk(kind,ind,content):
 lines=content.splitlines();out=[];head=lines[1].strip() if len(lines)>1 else ''
 if kind=='app' and ind=='M':
  return '\n'.join(['',r'\cleardoublepage',r'\chapter{Construction Plate}',r'\thispagestyle{plain}',r'\begin{center}',r'\includegraphics[width=.94\textwidth,height=.75\textheight,keepaspectratio]{assets/TOO_taijitu_construction_plate_11.pdf}',r'\end{center}',''])
 if kind=='ch':
  out+=['',r'\setcounter{chapter}{'+str(ind-1)+'}', '# '+head,'']
  body=lines[2:]
  if REVISION<19 and ind in (13,66,85,87,93,118,124):out += [r'\begingroup',r'\setlength{\parskip}{0pt}' if ind in (66,85,93,124) else r'\setlength{\parskip}{0.03em}']
  if REVISION<19 and ind in (66,85,93):out += [r'\linespread{0.977}\selectfont']
  if REVISION<19 and ind==124:out += [r'\linespread{0.985}\selectfont']
 else:
  out+=['','# '+head,''];body=lines[2:]
 f_for=sorted(figures.get((kind,ind),[]),key=lambda f:f['no'])
 groups=collections.defaultdict(list)
 for f in f_for: groups[target_section(ind,content,f)].append(f)
 inserted=set(); cur_sec=None;source_heading_seen=False
 def insert(section):
  if section in inserted:return
  inserted.add(section)
  for f in groups.get(section,[]):
   # Full source plate at original printed scale within the current section (not at chapter end).
   path=f['path'].replace('\\','/')
   if REVISION>=19:
    reader=STABLE_TO_READER[f['no']]
    PLACEMENT_RECORDS[reader]={'stable_id':f['no'],'chapter_or_appendix':str(ind),'section':section,'basis':FIGURE_SECTIONS[reader]['basis']}
   out.extend(['',r'\phantomsection\label{fig:source-'+str(f['no'])+'}',r'\TOOqueueplate{'+str(f['page'])+r'}{'+path+r'}',''])
 for line in body:
  sec=re.match(r'^'+str(ind)+r'\.(\d+)\s+(.+)$',line) if kind=='ch' else None
  appsec=re.match(r'^'+str(ind)+r'\.(\d+)\s+(.+)$',line) if kind=='app' else None
  if sec:
   if cur_sec is not None:insert(cur_sec)
   else: insert(None)
   cur_sec=int(sec.group(1))
   out.extend(['','## '+sec.group(2).strip(),''])
   if REVISION>=19:out.extend([r'\TOOsectionmarker{'+str(ind)+'.'+str(cur_sec)+'}',''])
  elif appsec:
   if cur_sec is not None:insert(cur_sec)
   else:insert(None)
   cur_sec=int(appsec.group(1))
   out.extend(['','## '+appsec.group(2).strip(),''])
   if REVISION>=19:out.extend([r'\TOOsectionmarker{'+str(ind)+'.'+str(cur_sec)+'}',''])
  elif line.strip()=='How this book was made':out.extend(['',r'\clearpage',r'\cleardoublepage',r'\chapter*{How this book was made}',r'\addcontentsline{toc}{chapter}{How this book was made}',''])
  elif REVISION>=19 and re.match(r'^[A-M0-9]+\.[0-9]+\.[0-9]+ ',line):
   out.extend(['','### '+line.split(' ',1)[1].strip(),''])
  elif REVISION>=19 and layout19.source_heading(line) is not None:
   out.extend(layout19.source_heading(line));source_heading_seen=True
  elif REVISION>=19 and kind=='ch' and ind in layout19.MISSING_SOURCE_HEADINGS and not source_heading_seen and re.match(r'^\[[0-9]+\]',line):
   out.extend(['',r'\subsection*{Source notes}','',line]);source_heading_seen=True
  elif line.strip()=='SOURCE NOTE':out.extend(['','### Source note',''])
  else:
   # Local, bounded proof-level expansion on the page preceding a single-line overflow.
   # Applied only when matching an exact source sentence in a named chapter.
   anchors={
      13:'As an exercise, begin with the main four-counter example.',
      48:'For the six-line system, the productive question',
      66:'Chapter 67 examines sharp propositions as subspaces.',
      85:'We begin with Tai Chi, reading an identified classical witness',
      107:'This makes time part of the structure of fitting response.',
      93:'[91] Julius O. Smith III'}
   if REVISION<19 and kind=='ch' and ind in anchors and anchors[ind] in line:
      out.extend(['',r'\enlargethispage{3\baselineskip}',''])
   out.append(line)
 insert(cur_sec)
 for missing in set(groups)-inserted:insert(missing)
 if REVISION<19 and kind=='ch' and ind in (13,66,85,87,93,118,124):out.extend(['',r'\endgroup'])
 return '\n'.join(out)

def preface():
 if REVISION>=19:return layout19.render_preface(intro)
 lines=intro.splitlines();out=[]
 for l in lines:
  if l.strip()=='INTRODUCTION':out+=['',r'\chapter*{Introduction}',r'\addcontentsline{toc}{chapter}{Introduction}',r'\markboth{Introduction}{Introduction}','']
  elif re.match(r'^PART [IVXLCDM]+\s+—\s+',l):
   # Introduction contains a prose tour; no part changes until actual Part I.
   out.append(l)
  else:out.append(l)
 return '\n'.join(out)

def creation_afterword():
 return '\n'.join(['',r'\clearpage',r'\cleardoublepage',r'\chapter*{How this book was made}',r'\addcontentsline{toc}{chapter}{How this book was made}','',AFTERWORD,''])

MACHINE_NOTE_TEMPLATE=(ROOT/os.environ.get('AMTO_MACHINE_NOTE',f'machine_note_template_{REVISION}.md' if REVISION>=19 else 'machine_note_template_15.md')).read_text(encoding='utf-8')
def machine_note(vname=None):
 cover={None:('the complete edition','Parts I--XII','Chapters 1--132 and Appendices A--M'),
        'I':('Volume I of three','Parts I--V','Chapters 1--49'),
        'II':('Volume II of three','Parts VI--IX','Chapters 50--99'),
        'III':('Volume III of three','Parts X--XII','Chapters 100--132 and Appendices A--M')}[vname]
 body=MACHINE_NOTE_TEMPLATE.replace('{{EDITION}}',cover[0]).replace('{{PARTS}}',cover[1]).replace('{{COVERAGE}}',cover[2]).replace('{{MASTER_SHA256}}',master_sha)
 if REVISION>=19:body=body.replace('{{MASTER_FILENAME_TEX}}',SRC.name.replace('_',r'\_'))
 body=body.replace('SPDX-License-Identifier: CC0-1.0\n','')
 return '\n'.join(['',r'\cleardoublepage',r'\chapter*{A Note for Machine Readers}',r'\addcontentsline{toc}{chapter}{A Note for Machine Readers}',r'\markboth{A Note for Machine Readers}{A Note for Machine Readers}',body,r'\clearpage',''])


def title_page(volume_label=None, contents_line=None):
  arr=['',r'\begin{titlepage}',r'\thispagestyle{empty}',
       r'\vspace*{0.88in}',
       r'\begin{center}',
       r'{\Huge\bfseries A MATHEMATICAL THEORY\par OF OPPOSITES\par}',
       r'\vspace{0.58in}',
       r'\includegraphics[height=4.60in,width=4.60in,keepaspectratio]{assets/TOO_taijitu_upright_11.pdf}',
       r'\par',r'\vspace{0.62in}']
  if volume_label:
     arr += [r'{\large\bfseries\sffamily '+volume_label+r'\par}',r'\vspace{0.14in}',
             r'{\small\sffamily '+contents_line+r'\par}']
  arr += [r'\end{center}',r'\end{titlepage}',
          r'\clearpage',r'\thispagestyle{empty}',r'\null\vfill',
          r'\begin{center}{\scriptsize\sffamily Dedicated to the public domain under CC0 1.0 Universal (CC0-1.0).\par}',
          r'\vspace{3pt}{\scriptsize\sffamily \url{https://creativecommons.org/publicdomain/zero/1.0/}\par}\end{center}',
          r'\vspace*{0.4in}\clearpage',r'\tableofcontents',r'\cleardoublepage','']
  return "\n".join(arr)
def volume_front(vname):
  labels={'I':('Volume I: Foundations','Parts I--V'),
          'II':('Volume II: Dynamics and Arts','Parts VI--IX'),
          'III':('Volume III: Choice and Inquiry','Parts X--XII and Appendices A--M')}
  return title_page(*labels[vname])

def out_markdown(vname):
 lo,hi=volume[vname]
 arr=[]
 arr.append(volume_front(vname))
 arr.append(machine_note(vname))
 if vname=='I': arr.append(preface())
 elif vname=='II':arr.extend(['',r'\setcounter{part}{5}',''])
 elif vname=='III':arr.extend(['',r'\setcounter{part}{9}',''])
 for ch in range(lo,hi+1):
  p=part_for_ch[ch]
  if starts[p]==ch:
   if REVISION>=19:arr.append(layout19.part_page(p,parts[p],PART_INTROS[p]))
   else:arr.extend(['',r'\cleardoublepage',r'\part{'+parts[p]+'}',''])
  arr.append(render_chunk('ch',ch,chunks[('ch',ch)]))
 if vname=='III':
  if REVISION>=19:arr.append(layout19.appendix_page(APPENDIX_INTRO))
  arr.extend(['',r'\appendix',''])
  for letter in 'ABCDEFGHIJKLM': arr.append(render_chunk('app',letter,chunks[('app',letter)]))
  arr.append(creation_afterword())
 else: arr.append(creation_afterword())
 return '\n'.join(arr)+'\n'
header=r'''
\usepackage{fontspec}
\usepackage{hyperref}
\usepackage{hyperxmp}
\setmainfont{DejaVu Serif}
\setsansfont{DejaVu Sans}
\setmonofont{DejaVu Sans Mono}
\usepackage{unicode-math}
\setmathfont{STIXTwoMath-Regular.otf}
\newfontfamily\cjkfont{AR PL UMing CN}
\usepackage{newunicodechar}
% Source-language characters retain their original Unicode text, rendered by CJK font.
\newunicodechar{勁}{{\cjkfont 勁}}
\newunicodechar{濟}{{\cjkfont 濟}}
\newunicodechar{動}{{\cjkfont 動}}
\newunicodechar{靜}{{\cjkfont 靜}}
\newunicodechar{剛}{{\cjkfont 剛}}
\newunicodechar{柔}{{\cjkfont 柔}}
\newunicodechar{走}{{\cjkfont 走}}
\newunicodechar{粘}{{\cjkfont 粘}}
\newunicodechar{虛}{{\cjkfont 虛}}
\newunicodechar{實}{{\cjkfont 實}}
\newunicodechar{力}{{\cjkfont 力}}
\newunicodechar{氣}{{\cjkfont 氣}}
\newunicodechar{意}{{\cjkfont 意}}
\newunicodechar{神}{{\cjkfont 神}}
\newunicodechar{劤}{{\cjkfont 劤}}
\newunicodechar{既}{{\cjkfont 既}}
\newunicodechar{未}{{\cjkfont 未}}

\usepackage{microtype}
\usepackage{fancyhdr}
\usepackage{pdfpages}
\usepackage{xurl}
\usepackage{emptypage}
\usepackage{tocloft}
\setlength{\cftchapnumwidth}{3.0em}
\usepackage{placeins}
\usepackage{graphicx}
\providecommand{\llbracket}{\mathopen{[\![}}
\providecommand{\rrbracket}{\mathclose{]\!]}}
\setlength{\emergencystretch}{6em}
\setlength{\footskip}{18pt}
\makeatletter
\renewcommand{\@pnumwidth}{2.6em}
\renewcommand{\@tocrmarg}{3.4em}
\makeatother
\setlength{\parindent}{1.15em}
\setlength{\parskip}{0.16em}
\setlength{\tabcolsep}{6pt}
\AddToHook{env/longtable/begin}{\small}
%% AMTO_PLATE_QUEUE_IMPLEMENTATION %%

% Bold Greek and \ell: STIX Two Math has no bold weight, so \boldsymbol would fall back to regular.
\AtBeginDocument{\renewcommand{\boldsymbol}[1]{\ifx\ell#1\pmb{\ell}\else\symbf{#1}\fi}}
\renewcommand{\arraystretch}{1.1}
\setcounter{tocdepth}{0}
\setcounter{secnumdepth}{2}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[LE,RO]{\small\sffamily A THEORY OF OPPOSITES}
\fancyhead[LO,RE]{\small\sffamily\nouppercase{\leftmark}}
\fancyfoot[LE,RO]{\small\thepage}
\renewcommand{\headrulewidth}{0.3pt}
\fancypagestyle{plain}{\fancyhf{}\fancyfoot[LE,RO]{\small\thepage}\renewcommand{\headrulewidth}{0pt}}
\sloppy
'''
queue_module=f'too_plate_queue_{REVISION}.tex' if REVISION>=19 else 'too_plate_queue_18.tex'
header=header.replace('%% AMTO_PLATE_QUEUE_IMPLEMENTATION %%', (ROOT/queue_module).read_text())
header=header.replace('A THEORY OF OPPOSITES','A MATHEMATICAL THEORY OF OPPOSITES')
header=header.replace(r'\sloppy',r'\AtBeginDocument{\hypersetup{pdftitle={A Mathematical Theory of Opposites},pdfauthor={},pdfcopyright={Dedicated to the public domain under CC0 1.0 Universal (CC0-1.0)},pdflicenseurl={https://creativecommons.org/publicdomain/zero/1.0/}}}'+'\n'+r'\sloppy')
if REVISION>=19:header+='\n'+(ROOT/f'too_layout_{REVISION}.tex').read_text(encoding='utf-8')
(OUT/'header.tex').write_text(header)
manifest={'input':str(SRC.relative_to(ROOT)),'publication':'primary complete work plus supplemental three-volume print','figures':{},'volumes':{},'source_inline_math':'explicit in master; no rewrite in build'}
for vname,(lo,hi) in volume.items():
 name='Volume_'+vname
 md=out_markdown(vname)
 if REVISION>=19:md=layout19.format_markdown(md,name,OUT)
 (OUT/(name+'.md')).write_text(md)
 for ch in range(lo,hi+1):
  if ('ch',ch) in figures:manifest['figures']['ch'+str(ch)]=[f['no'] for f in figures[('ch',ch)]]
 if vname=='III':
  for letter in 'ABCDEFGHIJKLM':
   if ('app',letter) in figures:manifest['figures']['app'+letter]=[f['no'] for f in figures[('app',letter)]]
 manifest['volumes'][vname]={'chapters':[lo,hi],'markdown_words':len(md.split()),'original_figure_plates':len(re.findall(r'\\TOOqueueplate',md))}
 # Future automatic replacements scoped to raw text only.
 # Full-text markdown is available for independent audit.
 (OUT/(name+'_math.md')).write_text(md)
# Complete master is generated from same source chunks and placements, not from merged volume PDFs.
all_parts=[title_page(),machine_note(),preface()]
for chapter_number in range(1,133):
 p=part_for_ch[chapter_number]
 if starts[p]==chapter_number:
  if REVISION>=19:all_parts.append(layout19.part_page(p,parts[p],PART_INTROS[p]))
  else:all_parts += ['',r'\cleardoublepage',r'\part{'+parts[p]+'}','']
 all_parts.append(render_chunk('ch',chapter_number,chunks[('ch',chapter_number)]))
if REVISION>=19:all_parts.append(layout19.appendix_page(APPENDIX_INTRO))
all_parts += ['',r'\appendix','']
for letter in 'ABCDEFGHIJKLM':all_parts.append(render_chunk('app',letter,chunks[('app',letter)]))
all_parts.append(creation_afterword())
complete='\n'.join(all_parts)
if REVISION>=19:complete=layout19.format_markdown(complete,'Complete_Master',OUT)
(OUT/'Complete_Master_math.md').write_text(complete)
if REVISION>=19:
 if set(PLACEMENT_RECORDS)!=set(range(1,117)):raise AssertionError('Expected 116 explicit figure assignments')
 (ROOT/f'reports/FIGURE_SECTION_ASSIGNMENTS_{REVISION}.json').write_text(json.dumps({'revision':REVISION,'figures':PLACEMENT_RECORDS,'part_introduction_words':{p:len(v.split()) for p,v in PART_INTROS.items()},'appendix_introduction_words':len(APPENDIX_INTRO.split())},indent=2)+'\n')
(OUT/'build_manifest.json').write_text(json.dumps(manifest,indent=2))
print(json.dumps({'volumes':manifest['volumes'],'math_replacements':0,'unique_figure_nos':len({n for z in manifest['figures'].values() for n in z})},indent=2))
