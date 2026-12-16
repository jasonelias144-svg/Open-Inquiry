"""Pages where text is set in a typewriter (monospace) font.
Usage: python3 -I monofont.py book.pdf
Lists each page with spans whose font name contains 'Mono' or 'Typewriter' or
'Courier', with the first few such spans."""
import sys
try:
    import pymupdf as fitz
except ImportError:  # PyMuPDF older than 1.24 has only the fitz name
    import fitz
d = fitz.open(sys.argv[1])
for i, p in enumerate(d):
    spans = [s['text'].strip() for b in p.get_text('dict')['blocks'] for l in b.get('lines', [])
             for s in l['spans'] if any(k in s['font'] for k in ('Mono', 'Typewriter', 'Courier')) and s['text'].strip()]
    if spans:
        print(i + 1, len(spans), spans[:5], sep='\t')
