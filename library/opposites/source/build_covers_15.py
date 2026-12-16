from pathlib import Path
import subprocess,fitz
R=Path(__file__).resolve().parent
p=R/'covers';p.mkdir(exist_ok=True)
labels=[('Complete',''),('Volume_I','Volume I: Foundations'),('Volume_II','Volume II: Dynamics and Arts'),('Volume_III','Volume III: Choice and Inquiry')]
for name,label in labels:
 body=r'''\documentclass[11pt,letterpaper]{article}
\usepackage[paperwidth=8.5in,paperheight=11in,margin=0in]{geometry}
\usepackage{graphicx,fontspec}
\setmainfont{DejaVu Serif}
\setsansfont{DejaVu Sans}
\pagestyle{empty}
\begin{document}
\begin{center}
\vspace*{1.38in}
{\Huge\bfseries A MATHEMATICAL THEORY\par OF OPPOSITES\par}
\vspace{0.62in}
\setlength{\fboxrule}{0.6pt}\setlength{\fboxsep}{7pt}
\fbox{\includegraphics[width=5.44in,keepaspectratio]{../assets/TOO_taijitu_construction_plate_11.pdf}}
\par\vspace{0.46in}
'''
 if label:body += r'{\small\sffamily '+label+r'\par}'+'\n'
 body+=r'''\end{center}
\end{document}
'''
 f=p/(name+'_Front_Cover_15.tex');f.write_text(body)
 q=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error',f.name],cwd=p,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=110)
 if q.returncode:raise RuntimeError((name,q.stdout.decode(errors='replace')[-2200:]))
 output=p/(name+'_Front_Cover_15.pdf');doc=fitz.open(output)
 assert len(doc)==1 and int(doc[0].rect.width)==612 and int(doc[0].rect.height)==792
 print(name,output.stat().st_size)
