"""Compare two PDFs page by page: page counts, and which pages' extracted text differs.
Usage: pagetext.py A.pdf B.pdf"""
import sys, fitz
A, B = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])
d = [i + 1 for i in range(min(len(A), len(B))) if A[i].get_text() != B[i].get_text()]
print(sys.argv[2].split('/')[-1], 'pages', len(A), len(B), 'pages whose text differs:', len(d), d[:20])
