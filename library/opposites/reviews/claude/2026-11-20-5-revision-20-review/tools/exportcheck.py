"""Check that the text export holds the master exactly, once its added blocks are removed.

python3 -I exportcheck.py EXPORT.md MASTER.txt
Removes the licence line and machine note at the top and each block between
<!-- FIGURE_INSERT_BEGIN n --> and <!-- FIGURE_INSERT_END n --> (with its closing line),
then compares the rest with the master byte for byte. Also checks that the figure blocks
are numbered 1 to 116, each once, each block opening and closing with
the same number (figure numbers do not run in text order).
"""
import sys, re, hashlib

md = open(sys.argv[1], encoding='utf-8').read()
master = open(sys.argv[2], encoding='utf-8').read()
begins = [int(n) for n in re.findall(r'<!-- FIGURE_INSERT_BEGIN (\d+) -->', md)]
ends = [int(n) for n in re.findall(r'<!-- FIGURE_INSERT_END (\d+) -->', md)]
t = re.sub(r'\ASPDX-License-Identifier: CC0-1.0\n<!-- MACHINE_NOTE_BEGIN -->.*?<!-- MACHINE_NOTE_END -->\n\n', '', md, flags=re.S)
t = re.sub(r'<!-- FIGURE_INSERT_BEGIN (\d+) -->\n.*?<!-- FIGURE_INSERT_END \1 -->\n', '', t, flags=re.S)
print('figure blocks', len(begins), '| each of 1..116 once:', sorted(begins) == list(range(1, 117)), '| ends match begins:', ends == begins)
print('recovered sha256', hashlib.sha256(t.encode()).hexdigest())
print('master    sha256', hashlib.sha256(master.encode()).hexdigest())
print('identical:', t == master)
