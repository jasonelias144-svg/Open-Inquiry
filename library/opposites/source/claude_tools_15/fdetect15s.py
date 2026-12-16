# Claude, Revision 15: any mathematical symbol outside markup, Chapter 1 to Appendix L
# (code blocks and multi-line displays skipped). A measure that does not depend on
# what stands next to the symbol, so it sees what the Revision 14 measures missed.
# Usage: python3 -I fdetect15s.py MASTER OUT_JSON
import re, sys, json, collections
L = open(sys.argv[1], encoding='utf8').read().split('\n')
start = next(i for i, l in enumerate(L) if l.strip() == 'CHAPTER 1')
stop = next(i for i, l in enumerate(L) if l.strip() == 'APPENDIX L')
SYM = set('=≠<>≤≥∈∉⊆⊂⊇⊃→↦≈∼≡⇒⇔+−×∘^_⊕⊗∀∃¬∧∨∂∇√Σ∏∫∞⟨⟩‖⊥†∅±∓ℏℝℕℤℚℂ∣⋅∪∩↔←⊤⊢⊨∝≪≫⌊⌋⌈⌉') | set('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿᵀᵏⁱ₀₁₂₃₄₅₆₇₈₉₊₋ₙᵢⱼₖₘₜₓ')
inb = disp = False; hits = []
for i in range(start, stop):
    s = L[i]
    if s.startswith('```'): inb = not inb; continue
    if inb: continue
    if disp:
        if '\\]' in s: disp = False; s = s.split('\\]', 1)[1]
        else: continue
    if '\\[' in s and '\\]' not in s.split('\\[', 1)[1]: disp = True; s = s.split('\\[', 1)[0]
    t = re.sub(r'\\\[.*?\\\]', '', s); t = re.sub(r'\\\(.*?\\\)', '', t)
    t = re.sub(r'https?://\S+', '', t); t = re.sub(r'`[^`]*`', '', t)
    for m in re.finditer(r'\S+', t):
        w = m.group(0)
        if any(c in SYM for c in w):
            hits.append({'line': i + 1, 'word': w, 'syms': ''.join(sorted({c for c in w if c in SYM})), 'ctx': t[max(0, m.start() - 40):m.end() + 40]})
json.dump(hits, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
print(len(hits), 'words on', len({h['line'] for h in hits}), 'lines')
print(collections.Counter(c for h in hits for c in h['syms']).most_common())
