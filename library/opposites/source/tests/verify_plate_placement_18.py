#!/usr/bin/env python3
# SPDX-License-Identifier: CC0-1.0
"""Exercise next-page placement, longtable waiting and FIFO order in an actual PDF.

Run from any directory using the same XeLaTeX environment as the book build.
This creates only a temporary test directory; no package file is modified.
"""
from pathlib import Path
import json
import re
import shutil
import subprocess
import tempfile
import fitz

ROOT = Path(__file__).resolve().parents[1]
TEX = r'''
\documentclass[twoside,openany]{book}
\usepackage{graphicx,eso-pic,longtable,hyperref}
\input{too_plate_queue_18.tex}
\begin{document}
\chapter{First}
Page \thepage. ANCHOR ONE\label{a}
\TOOqueueplate{1}{plates.pdf}
\newpage
Page \thepage. Text after the first plate.
\newpage
Page \thepage. ANCHOR TWO\label{b}
\TOOqueueplate{2}{plates.pdf}
\TOOqueueplate{3}{plates.pdf}
\begin{longtable}{ll}
\hline
Long table begins&\rule{0pt}{2in} first row\\
Second&\rule{0pt}{2in} second row\\
Third&\rule{0pt}{2in} third row\\
Fourth&\rule{0pt}{2in} fourth row\\
Fifth&\rule{0pt}{2in} fifth row\\
\hline
\end{longtable}
End of table text.
\newpage
Page \thepage. Text after the delayed plates.
\chapter{Last}
Final page.
\end{document}
'''
with tempfile.TemporaryDirectory(prefix='amto-plate-queue-18-') as tmp:
    work = Path(tmp)
    shutil.copyfile(ROOT / 'too_plate_queue_18.tex', work / 'too_plate_queue_18.tex')
    shutil.copyfile(ROOT / 'assets/TOO_pilot_figures_public_08.pdf', work / 'plates.pdf')
    (work / 'fixture.tex').write_text(TEX)
    for iteration in (1, 2):
        p = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error',
                            'fixture.tex'], cwd=work, capture_output=True, text=True)
        if p.returncode:
            raise RuntimeError(f'XeLaTeX pass {iteration} failed:\n{p.stdout}\n{p.stderr}')
    with fitz.open(work / 'fixture.pdf') as doc:
        texts = [page.get_text() for page in doc]
    assert len(texts) == 9, len(texts)
    expected_plates = {2: 1, 6: 3, 7: 22}
    actual_plates = {}
    for page, text in enumerate(texts, 1):
        found = re.search(r'FIGURE\s+(\d+)\s*/', text)
        if found:
            actual_plates[page] = int(found.group(1))
    assert actual_plates == expected_plates, actual_plates
    expected_text = {1: 'ANCHOR ONE', 3: 'Text after the first plate.',
                     4: 'ANCHOR TWO', 5: 'End of table text.',
                     8: 'Text after the delayed plates.', 9: 'Final page.'}
    for page, phrase in expected_text.items():
        assert phrase in texts[page - 1], (page, phrase)
    print(json.dumps({'status': 'PASS', 'pages': len(texts),
                      'first_plate_immediately_after_anchor': True,
                      'waited_for_longtable': True,
                      'queued_plates_in_source_order': True,
                      'text_resumes_after_plates': True,
                      'plate_page_to_figure': actual_plates}, indent=2))
