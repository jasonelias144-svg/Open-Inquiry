#!/usr/bin/env python3
"""underfull.py ENGINE.log MASTER.txt: for each underfull line the engine reports, find the master line
(paragraph) its readable words come from, and count those whose paragraph prints a web address.
Words are compared with spaces, hyphens and markup removed; a snippet with fewer than 12 readable
letters is reported as not placed. Run with python3 -I."""
import sys, re
t = open(sys.argv[1], encoding='utf-8', errors='replace').read()
M = open(sys.argv[2], encoding='utf-8').read().split('\n')
key = lambda s: re.sub(r'[^A-Za-z]', '', s).lower()
plainM = [key(re.sub(r'\\\(.*?\\\)|https?://\S+|\\[A-Za-z]+', '', l)) for l in M]
blocks = re.findall(r'Underfull \\hbox \(badness (\d+)\) in paragraph at lines \d+--\d+\n(.*?)\n\s*\[\]', t, re.S)
url = unplaced = 0
for bad, s in blocks:
    s = re.sub(r'\\TU/\S+', ' ', s.replace('\n', '')); s = re.sub(r'\$[^$]*\$|\[\]', ' ', s)
    k = key(s)
    if len(k) < 12: unplaced += 1; continue
    hit = [i for i, l in enumerate(plainM) if k[:40] in l]
    if not hit: unplaced += 1; continue
    if 'http' in M[hit[0]]: url += 1
print('underfull lines', len(blocks), '| in a paragraph that prints a web address:', url, '| not placed:', unplaced)
