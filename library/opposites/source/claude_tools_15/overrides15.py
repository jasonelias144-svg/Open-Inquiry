# Claude's hand decisions for Revision 15, each read in context (notes in review_notes15.txt).
# KEEPR: (first line, last line, letters) that stay text there: labels, names, the pronoun I.
# KEEP: {line: chunks} kept as text. FORCE: {line: letters} that are letters, not articles.
# O: hand corrections applied after the proposer, (old, new, reason), each asserted to occur once.
KEEPR = [
    (11983, 12000, 'CD'), (12542, 12560, 'CD'), (27498, 27540, 'CD'),   # EX20 choice labels
    (23900, 24080, 'I'), (25600, 25610, 'I'), (34333, 34333, 'I'),      # Contrapunctus I
    (24380, 24392, 'AB'),                                               # Route A, Route B
    (34260, 34272, 'ABCDEFGHIJ'), (34356, 34369, 'ABCDEFGHIJ'),         # appendix letters
    (26381, 26381, 'I'), (26403, 26403, 'I'), (27478, 27478, 'I'),      # the pronoun I
    (27634, 27634, 'I'), (27670, 27670, 'I'), (27743, 27743, 'I'),
    (25302, 25303, 'VX'),                                               # source chapter numerals
    (17538, 17538, 'A'), (29778, 29778, 'A'), (30465, 30465, 'A'), (30654, 30654, 'A'),
    (34317, 34317, 'A'), (34417, 34417, 'A'), (29787, 29787, 'A'),      # articles
    (20127, 20132, 'CmN'), (20363, 20363, 'CVN'), (20964, 20964, 'J'),  # units named as units
]
KEEP = {
    21418: {'='}, 32192: {'m=200'},
}
FORCE = {
    1224: {'A'},  # "A records red-marked cards": the set A, not the article
}
O = {}

ART = 'an article swallowed into the formula before it (since Master 13)'
WORD = 'a word swallowed into a formula (since Master 13)'
SUB = 'a subscript lost as a plain letter (since Master 13)'
def _art(old):
    return (old, old.replace(' a\\)', '\\) a').replace(', a\\)', '\\), a'), ART)
O.update({
    8530: [_art('\\(f:X\\to Y a\\)')], 8976: [_art('\\(f:X\\to X a\\)')], 10501: [_art('\\(h:X\\to Y a\\)')],
    11288: [_art('\\(\\lambda\\leq1, a\\)')], 12307: [_art('\\(h:X\\to Y a\\)')], 12648: [_art('\\(q:X\\to V, a\\)')],
    13811: [_art('\\(q:X\\to V, a\\)')], 14379: [_art('\\(h:X\\to Y a\\)')], 14428: [_art('\\(\\varepsilon\\geq0, a\\)')],
    14839: [_art('\\(k=3, a\\)')], 14917: [_art('\\(k=0, a\\)')], 15732: [_art('\\(N\\geq3, a\\)')],
    16698: [_art('\\(p_{0}=0, a\\)')], 30370: [_art('\\(B\\geq4, a\\)')], 34106: [_art('\\(f:X\\to Y, a\\)')],
    29037: [_art('\\(E\\subseteq S a\\)'), _art('\\(h:S\\to Y a\\)')],
    12092: [_art('\\(2\\leq R<4, a\\)'), ('outside BR.', 'outside \\(B_{R}\\).', SUB)],
    14968: [('\\(h=0, z\\) remains', '\\(h=0\\), \\(z\\) remains', 'a letter swallowed into the formula before it')],
    34018: [('\\(g\\circ f, f\\) acts', '\\(g\\circ f\\), \\(f\\) acts', 'a letter swallowed into the formula before it')],
    9779: [('\\(xi=x_{i+3}\\)', '\\(x_{i}=x_{i+3}\\)', SUB)],
    18944: [('the input \\(is1^n\\).', 'the input is \\(1^{n}\\).', WORD),
            ('produces 1 \\(0^n\\)', 'produces \\(1\\,0^{n}\\)', 'the word 1 followed by n zeros, one formula'),
            ('\\(2^n-1\\) \\(to2^n\\)', '\\(2^{n}-1\\) to \\(2^{n}\\)', WORD)],
    19000: [('\\(by2^i\\)', 'by \\(2^{i}\\)', WORD)],
    13196: [('log_{2}m', '\\log_{2}m', 'a function name typed as letters inside a formula')],
    12065: [('belongs to BR exactly', 'belongs to \\(B_{R}\\) exactly', SUB)],
    12078: [('remain in BR.', 'remain in \\(B_{R}\\).', SUB)],
    12485: [('belong to BR.', 'belong to \\(B_{R}\\).', SUB)],
    12088: [('starts in FR,', 'starts in \\(F_{R}\\),', SUB)],
    12036: [('allocations xi with', 'allocations \\(x_{i}\\) with', SUB), ('costs ci,', 'costs \\(c_{i}\\),', SUB)],
    12042: [('terms ci xi must', 'terms \\(c_{i}x_{i}\\) must', SUB)],
    12623: [('every bit xi by \\(1-xi\\)', 'every bit \\(x_{i}\\) by \\(1-x_{i}\\)', SUB)],
    11722: [('Each zj is', 'Each \\(z_{j}\\) is', SUB)],
    12023: [('stock rn and incoming amount In, with inflow available before withdrawal Cn.',
             'stock \\(r_{n}\\) and incoming amount \\(I_{n}\\), with inflow available before withdrawal \\(C_{n}\\).', SUB)],
})

BROKE = 'one formula broken in pieces by earlier markup'
GLUE = 'a word glued to a formula'
BB = 'a blackboard letter lost: the reals or the complex numbers'
UNITT = 'units are upright text, as elsewhere in the book'
O.update({
    21697: [("\\(\\mu\\int U'\\eta'\\) \\(dy=G_{p}\\int\\eta\\) dy.", "\\(\\mu\\int U'\\eta'\\,dy=G_{p}\\int\\eta\\,dy\\).", BROKE)],
    21923: [('\\(2\\pi∫_{0}^\\infty r\\omega_z\\) dr', '\\(2\\pi\\int_{0}^{\\infty}r\\omega_{z}\\,dr\\)', BROKE)],
    16803: [("\\(EX09's |p|\\leq b\\)", "EX09's \\(|p|\\leq b\\)", GLUE)],
    14915: [('\\(\\mathrm{sqrt}(k)<1\\)', '\\(\\sqrt{k}<1\\)', 'a function name typed as letters')],
    15530: [('\\(\\mathrm{phase}-\\pi/2\\)', 'phase \\(-\\pi/2\\)', GLUE)],
    19053: [('\\(\\mathrm{family}\\{C_{n}\\}\\)', 'family \\(\\{C_{n}\\}\\)', GLUE)],
    16829: [('\\(\\mathrm{length}^{2}\\cdot\\mathrm{time}\\)', 'length²·time', UNITT)],
    17265: [('\\(\\mathrm{modulo}-2^{n}\\)', 'modulo-\\(2^{n}\\)', GLUE)],
    18963: [('\\(q1q0\\)', '\\(q_{1}q_{0}\\)', SUB), ('\\(a1a0\\)', '\\(a_{1}a_{0}\\)', SUB)],
    19007: [('\\(c_{n}\\) \\(y_{n−1}\\ldots y0\\)', '\\(c_{n}y_{n-1}\\ldots y_{0}\\)', BROKE)],
    19523: [('\\(\\operatorname{mixture}(1/4)\\sum_j|C_j\\rangle\\langle C_j|\\)', 'mixture \\((1/4)\\sum_j|C_j\\rangle\\langle C_j|\\)', GLUE)],
    24390: [("\\(\\mathrm{carrier}'s -\\pi/4\\)", "carrier's \\(-\\pi/4\\)", GLUE)],
    19465: [('\\(\\operatorname{basis}(\\lvert w\\rangle,\\lvert r\\rangle)\\)', 'basis \\((\\lvert w\\rangle,\\lvert r\\rangle)\\)', GLUE)],
    28055: [('\\(S\\cup\\{^{\\perp}\\}\\)', '\\(S\\cup\\{\\bot\\}\\)', 'the error marker is \\bot'), ('| \\(\\perp\\) |', '| \\(\\bot\\) |', 'the error marker is \\bot')],
    28058: [('\\(\\perp\\) otherwise', '\\(\\bot\\) otherwise', 'the error marker is \\bot')],
    30145: [('Person \\(\\times\\) Cue', '\\(\\mathrm{Person}\\times\\mathrm{Cue}\\)', BROKE)],
    30146: [('Person \\(\\times\\) Cue', '\\(\\mathrm{Person}\\times\\mathrm{Cue}\\)', BROKE)],
    30147: [('Cue \\(\\times\\) Cue', '\\(\\mathrm{Cue}\\times\\mathrm{Cue}\\)', BROKE)],
    29835: [('\\(\\mathrm{speaking}/\\mathrm{listening}\\)', 'speaking/listening', 'two words, not a formula')],
    32143: [('\\(\\mathrm{state}/\\mathrm{action}\\)', 'state/action', 'two words, not a formula')],
    28955: [('records out \\((u,\\ell,w)\\)', 'records \\(\\operatorname{out}(u,\\ell,w)\\)', GLUE)],
    29075: [('sum whole \\((a+b)\\)', 'sum \\(\\operatorname{whole}(a+b)\\)', GLUE)],
    30913: [('\\(\\int U\\) \\(dy=J_{0}\\)', '\\(\\int U\\,dy=J_{0}\\)', BROKE)],
    21614: [('\\(\\int w\\) \\(dy=J\\)', '\\(\\int w\\,dy=J\\)', BROKE)],
    32296: [('\\(\\exists y\\in X\\) \\(\\forall x\\in X:y=x\\)', '\\(\\exists y\\in X\\ \\forall x\\in X:y=x\\)', BROKE)],
    32435: [('div \\(u=0\\), and curl \\(u=0\\). But div \\(w=0\\) while curl \\(w=(0,0,2)\\)',
             '\\(\\operatorname{div} u=0\\), and \\(\\operatorname{curl} u=0\\). But \\(\\operatorname{div} w=0\\) while \\(\\operatorname{curl} w=(0,0,2)\\)', 'operator names outside the formula')],
    21315: [('div \\(u=0\\)', '\\(\\operatorname{div} u=0\\)', 'operator names outside the formula')],
    21364: [('div \\(u_{0}=0\\)', '\\(\\operatorname{div} u_{0}=0\\)', 'operator names outside the formula')],
    21939: [('div \\(u=-\\alpha/2', '\\(\\operatorname{div} u=-\\alpha/2', 'operator names outside the formula')],
    10447: [('\\(R^{6}\\)', '\\(\\mathbb{R}^{6}\\)', BB)],
    10469: [('\\(F2[t]\\)', '\\(\\mathbb{F}_{2}[t]\\)', 'the field with two elements'), ('\\(F2^{6}\\)', '\\(\\mathbb{F}_{2}^{6}\\)', 'the field with two elements')],
    11576: [('\\(Ci\\cap Cj\\)', '\\(C_{i}\\cap C_{j}\\)', SUB)],
    11591: [('\\(C12,C23,C31\\)', '\\(C_{12},C_{23},C_{31}\\)', SUB)],
    11595: [('| C12 and C23 |', '| \\(C_{12}\\) and \\(C_{23}\\) |', SUB)],
    11596: [('| C23 and C31 |', '| \\(C_{23}\\) and \\(C_{31}\\) |', SUB)],
    11597: [('| C31 and C12 |', '| \\(C_{31}\\) and \\(C_{12}\\) |', SUB)],
    9624: [('pairs([k],x)', 'pairs \\(([k],x)\\)', 'a pair outside markup with a lost space')],
    10341: [('\\(|\\langle u,v\\rangle|/(\\|u\\|\\) \\(\\|v\\|\\))', '\\(|\\langle u,v\\rangle|/(\\|u\\|\\,\\|v\\|)\\)', BROKE)],
    10561: [('\\to R\\)', '\\to\\mathbb{R}\\)', BB)],
    12991: [('\\(X=R^{2}\\)', '\\(X=\\mathbb{R}^{2}\\)', BB)],
    10262: [('over \\(R\\)', 'over \\(\\mathbb{R}\\)', BB)],
    10300: [('Over \\(R\\)', 'Over \\(\\mathbb{R}\\)', BB)],
    10324: [('In \\(C\\) viewed as a vector space over \\(R\\)', 'In \\(\\mathbb{C}\\) viewed as a vector space over \\(\\mathbb{R}\\)', BB),
            ('Viewed over \\(C\\)', 'Viewed over \\(\\mathbb{C}\\)', BB)],
    10402: [('involution on \\(C\\)', 'involution on \\(\\mathbb{C}\\)', BB)],
    10473: [('completeness of \\(R\\) or \\(C\\)', 'completeness of \\(\\mathbb{R}\\) or \\(\\mathbb{C}\\)', BB)],
    11195: [('\\(y\\in R\\)', '\\(y\\in\\mathbb{R}\\)', BB)],
    20226: [('\\(a\\varphi/(k_{e}\\) \\(q\\))', '\\(a\\varphi/(k_{e}q)\\)', BROKE), ('\\(a^{2}E/(k_{e}\\) \\(q\\))', '\\(a^{2}E/(k_{e}q)\\)', BROKE)],
    20702: [('\\(J=∫_(-h)^h\\) \\(U\\) \\(dy=2G_p\\) \\(h^{3}/(3\\mu)\\)', '\\(J=\\int_{-h}^{h}U\\,dy=2G_{p}h^{3}/(3\\mu)\\)', BROKE)],
    21577: [('\\(K=∫_V\\) \\(k\\) dV', '\\(K=\\int_{V}k\\,dV\\)', BROKE)],
    22290: [('\\(k\\) has units \\(N/m, c\\) has units', '\\(k\\) has units N/m, \\(c\\) has units', UNITT)],
    24357: [('\\(k_{f}\\) \\(t\\) m\u0307(t)', '\\(k_{f}t\\dot{m}(t)\\)', BROKE)],
    23479: [('have units \\(N, N\\cdot s, J\\) and \\(W\\) respectively', 'have units N, N·s, J and W respectively', UNITT)],
    22796: [('\\(\\beta/\\nu=1, P\\) has', '\\(\\beta/\\nu=1\\), \\(P\\) has', 'a letter swallowed into the formula before it')],
    32116: [('| \\(v\\); Av |', '| \\(v\\); \\(Av\\) |', 'a product outside markup')],
    32148: [('| \\(\\partial_t\\) \\(f\\); ḟ |', '| \\(\\partial_{t}f\\); \\(\\dot{f}\\) |', BROKE)],
    32877: [('| Cx | Rx | Sx | Tx |', '| \\(Cx\\) | \\(Rx\\) | \\(Sx\\) | \\(Tx\\) |', 'products outside markup')],
    33843: [('\\(k_{e}\\) has units \\(N\\cdot m^{2}/C^{2}\\). \\(E\\) has units \\(N/C, \\varphi\\) has units J/C',
             '\\(k_{e}\\) has units N·m²/C². \\(E\\) has units N/C, \\(\\varphi\\) has units J/C', UNITT)],
    20131: [('Volt, \\(V=J/C\\)', 'Volt, V = J/C', UNITT)],
    20161: [('giving \\(N m/C=J/C\\)', 'giving N·m/C = J/C', UNITT)],
    20770: [('units \\(J\\cdot s\\)', 'units J·s', UNITT)],
    20906: [('units \\(J\\cdot s\\)', 'units J·s', UNITT)],
    23439: [('\\((12,7) N\\cdot m\\) and \\((7,2) N\\cdot m\\)', '(12,7) N·m and (7,2) N·m', UNITT)],
    30528: [('in \\(N\\cdot m^{2}/C^{2}\\)', 'in N·m²/C²', UNITT)],
    12440: [('\\(K\\theta\\)', '\\(K_{\\theta}\\)', SUB), ('\\(v\\theta\\)', '\\(v_{\\theta}\\)', SUB)],
    13911: [('centered at hatξ with', 'centered at \\(\\hat{\\xi}\\) with', 'an accent typed as a word')],
    21772: [('\\(\\Gamma_{C}=∫_S\\) ω·n dA', '\\(\\Gamma_{C}=\\int_{S}\\omega\\cdot n\\,dA\\)', BROKE)],
    29348: [('positive-μ model', 'positive-\\(\\mu\\) model', 'a letter outside markup')],
    15576: [('\\(\\Delta^{*}\\)', '\\(\\Delta_{*}\\)', 'the chapter writes \\Delta_{*}')],
    15585: [('\\(\\Delta^{*}\\)', '\\(\\Delta_{*}\\)', 'the chapter writes \\Delta_{*}')],
    10806: [('\\(r*=√(\\mu/g)\\)', '\\(r^{*}=\\sqrt{\\mu/g}\\)', 'the chapter writes r^{*}')],
    33689: [('\\(r*=√(\\mu/g), u=r/r*\\)', '\\(r^{*}=\\sqrt{\\mu/g}, u=r/r^{*}\\)', 'the appendix writes r^{*}')],
    33246: [('=r*\\exp(i\\omega t)', '=r^{*}\\exp(i\\omega t)', 'the appendix writes r^{*}')],
    20927: [('\\(\\delta S+∫\\sum_{a}\\) \\(Q_{a}\\eta_{a}\\) \\(dt=0\\)', '\\(\\delta S+\\int\\sum_{a}Q_{a}\\eta_{a}\\,dt=0\\)', BROKE)],
    30433: [('(1/2)eᵗ-1/4', '(1/2)e^{t}-1/4', 'a Unicode superscript inside a formula')],
    14795: [('\\(e_{n}=(-1)^n\\) \\(c\\)', '\\(e_{n}=(-1)^{n}c\\)', BROKE)],
})

O.update({
    32059: [('| \\(:=\\); =; \\(\\neq\\) |', '| \\(:=\\); \\(=\\); \\(\\neq\\) |', 'the sign table sets every sign as a formula')],
    21589: [('ΔpQ', '\\(\\Delta pQ\\)', 'a product outside markup')],
    21610: [('ΔpQ', '\\(\\Delta pQ\\)', 'a product outside markup')],
})

TUP = 'a tuple broken into pieces by earlier markup'
O.update({
    14514: [('(\\(I_{4}\\pm\\sigma_{x}\\otimes\\sigma_{x})/2\\)', '\\((I_{4}\\pm\\sigma_{x}\\otimes\\sigma_{x})/2\\)', BROKE)],
    13200: [('\\(B=(B_{1}\\),...,\\(B_{6}\\))', '\\(B=(B_{1},\\ldots,B_{6})\\)', TUP)],
    14068: [('(\\(Y_{c}\\),\\(Y_{s})=(A,0)\\)', '\\((Y_{c},Y_{s})=(A,0)\\)', TUP)],
    14903: [('\\(s_{n}=(e_{n}\\),\\(e_{n−1}\\))', '\\(s_{n}=(e_{n},e_{n-1})\\)', TUP)],
    15667: [('\\(\\theta=(\\theta_{1}\\),…,\\(\\theta_{N}\\))', '\\(\\theta=(\\theta_{1},\\ldots,\\theta_{N})\\)', TUP)],
    19418: [('\\(a=(a_{00}\\),\\(a_{01}\\),\\(a_{10}\\),\\(a_{11}\\))', '\\(a=(a_{00},a_{01},a_{10},a_{11})\\)', TUP)],
    32415: [('\\(u=(u_{x}\\),\\(u_{y}\\),\\(u_{z}\\))', '\\(u=(u_{x},u_{y},u_{z})\\)', TUP)],
    19906: [('\\(r({b})=', '\\(r(\\{b\\})=', 'set braces that do not print'),
            ('\\(r({b})\\subseteq r(\\varnothing\\))', '\\(r(\\{b\\})\\subseteq r(\\varnothing)\\)', 'set braces that do not print; a bracket outside its formula')],
    21673: [('\\(\\int W_{c}\\) \\(d\\xi=4/3\\)', '\\(\\int W_{c}\\,d\\xi=4/3\\)', BROKE)],
})

O.update({
    19993: [('E^{\\perp}={0}', 'E^{\\perp}=\\{0\\}', 'set braces that do not print')],
    13283: [('(\\(X_{1}\\),\\(X_{2}\\))', '\\((X_{1},X_{2})\\)', TUP)],
    18759: [('(\\(\\rho_{A}\\),\\(\\rho_{B}\\))', '\\((\\rho_{A},\\rho_{B})\\)', TUP)],
})
