"""Print the master's prose with line numbers: display and inline mathematics, URLs and DOIs replaced by placeholders.
python3 -I prose.py master.txt > prose.txt"""
import sys, re
src = open(sys.argv[1], encoding='utf-8').read()
src = re.sub(r'\\\[.*?\\\]', lambda m: '⟨M⟩' + '\n' * m.group(0).count('\n'), src, flags=re.S)
src = re.sub(r'\\begin\{(\w+\*?)\}.*?\\end\{\1\}', lambda m: '⟨E⟩' + '\n' * m.group(0).count('\n'), src, flags=re.S)
for i, l in enumerate(src.split('\n')):
    s = re.sub(r'\\\(.*?\\\)', '⟨m⟩', l)
    s = re.sub(r'https?://\S+', '⟨u⟩', s)
    s = re.sub(r'\b10\.\d{4,}/\S+', '⟨doi⟩', s)
    print(f'{i+1}\t{s}')
