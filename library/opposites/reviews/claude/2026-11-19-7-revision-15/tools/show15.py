# Print decisions for reading: python3 -I show15.py P15.json FILTER_EXPR [WIDTH]
import json, sys
P = json.load(open(sys.argv[1], encoding='utf8'))
f = eval('lambda d: ' + sys.argv[2])
w = int(sys.argv[3]) if len(sys.argv) > 3 else 40
n = 0
for o in P:
    for d in o['dec']:
        if 'at' not in d or not f(d): continue
        k = d['at']; s = o['old']
        print(o['line'], '|', s[max(0, k - w):k].rjust(w), '[' + d['chunk'] + ']', s[k + len(d['chunk']):k + len(d['chunk']) + w], '=>', d.get('tex', '-') if d['mark'] else '(' + d['reason'] + ')')
        n += 1
print('shown', n)
