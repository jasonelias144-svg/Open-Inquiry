"""List master lines that continue a sentence after a display.
Usage: python3 -I contlines.py master.txt
A line is listed when the line before it is blank, the line before that closes a
display (\\] or $$), and the line itself begins with a lower-case letter."""
import sys, re
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
n = 0
for i in range(2, len(L)):
    if L[i-1].strip() == '' and L[i-2].strip() in ('\\]', '$$') and re.match(r'[a-z]', L[i]):
        n += 1
        print(f'{i+1}\t{L[i][:70]}')
print(n, 'continuations', file=sys.stderr)
