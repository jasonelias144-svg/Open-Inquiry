# Claude's judgements for the Revision 14 patch, on Master 13 line numbers.
# Read by fapply14.py. Each hand correction is (text in the line after the automatic
# steps, replacement, kind). kind 'markup' changes only markup; 'repair: ...' changes
# a character of the text, with the reason.

# Spans fmark.py proposes that are text and stay as they are.
SKIP_ALWAYS = {'0=yin', '1=', '**', '/tie', 'B3/C5'}
SKIP = {
    11233: {'='},
    18959: {'=00', '=01', '=10', '0=01', '1=10'},
    19009: {'/'},
    20132: {'m²/C²'},
    20146: {'N/C'},
    20644: {'J=N·m'},
    20645: {'W=J/s'},
    23828: {'5.1→5.2', '5.2→5.3', '5.4→6.1'},
    23892: {'5.1→5.2', '5.2→5.3', '5.4→6.1'},
}

# Lines where digits lost from subscripts inside markup are restored (x1 -> x_{1}),
# and the tokens on them that are not subscripts.
SUBFIX_LINES = {8544, 8647, 8649, 9183, 9799, 10286, 10345, 10463, 10471, 10484, 10885, 11378,
                11441, 11470, 11489, 11529, 11531, 11599, 11660, 11667, 11695, 11759, 12269,
                12271, 12475, 12513, 12521, 18986}
SUBFIX_EXCLUDE = {10463: {'C0'}}  # C0 is the complement map applied to the zero word

# Words followed by a number that are names, not lost spaces.
UNGLUE_KEEP = {'atan', 'sharp', 'natural', 'flat', 'log'}

# Lines where the comma rule must not run.
NO_COMMA_FIX = set()

# Lines left exactly as they are.
UNTOUCHED = set()

SUBS = 'repair: subscript lost'
BB = 'repair: blackboard letter lost'
SP = 'repair: space lost'
DOI = 'repair: a DOI set as mathematics'
KET = 'repair: kets written with >'

O = {
 2391: [("g(0).", r"\(g(0)\).", 'markup')],
 2614: [(r"\(10.1016/S0019-9958(65)90241-X\)", "10.1016/S0019-9958(65)90241-X", DOI)],
 8621: [("is log4.", r"is \(\log 4\).", 'markup')],
 8649: [("and s0, with codomain W0, is", r"and \(s_{0}\), with codomain \(W_{0}\), is", SUBS)],
 9288: [(r"\(d_{log}(x,y)=|log\) x−log y|", r"\(d_{\log}(x,y)=|\log x-\log y|\)", 'markup')],
 9290: [("For example,16/x", r"For example, \(16/x\)", SP)],
 9332: [("Solution from z0", r"Solution from \(z_{0}\)", SUBS)],
 9335: [(r"\(e^t\) z0", r"\(e^{t}z_{0}\)", SUBS)],
 9698: [("with x1 the bottom line and x6 the top line", r"with \(x_{1}\) the bottom line and \(x_{6}\) the top line", SUBS),
        ("calculations,0 denotes", "calculations, 0 denotes", SP)],
 9700: [("(x1,x2,x3)", r"\((x_{1},x_{2},x_{3})\)", SUBS), ("(x4,x5,x6)", r"\((x_{4},x_{5},x_{6})\)", SUBS)],
 9789: [("For example,100001 is fixed by R;100100 is fixed by S;", "For example, 100001 is fixed by R; 100100 is fixed by S;", SP)],
 10236: [(r"the real field R, the complex field C, and the binary field \(F2=\{0,1\}\). In F2,",
          r"the real field \(\mathbb{R}\), the complex field \(\mathbb{C}\), and the binary field \(\mathbb{F}_{2}=\{0,1\}\). In \(\mathbb{F}_{2}\),", BB + '; subscript lost')],
 10240: [("vectors v1,…,vk", r"vectors \(v_{1},\ldots,v_{k}\)", SUBS)],
 10345: [(r"\(R^{2}\)", r"\(\mathbb{R}^{2}\)", BB)],
 10349: [(r"| e1 and \(-e1\) |", r"| \(e_{1}\) and \(-e_{1}\) |", SUBS)],
 10350: [("| e1 and e2 |", r"| \(e_{1}\) and \(e_{2}\) |", SUBS)],
 10351: [(r"| e1 and \(e1+e2\) |", r"| \(e_{1}\) and \(e_{1}+e_{2}\) |", SUBS)],
 10365: [(r"\(C^{2}\)", r"\(\mathbb{C}^{2}\)", BB)],
 10376: [(r"The pairs e0,e1 and \(e+\),\(e-\) are", r"The pairs \(e_{0},e_{1}\) and \(e_{+},e_{-}\) are", SUBS),
         (r"But ⟨e0,\(e+\rangle=1/\sqrt{2}\)", r"But \(\langle e_{0},e_{+}\rangle=1/\sqrt{2}\)", SUBS)],
 10400: [("pair e1,e2 to (1,0),(1,1)", r"pair \(e_{1},e_{2}\) to \((1,0),(1,1)\)", SUBS)],
 10412: [("basis e1,…,ek of E", r"basis \(e_{1},\ldots,e_{k}\) of E", SUBS),
         (r"\(v-P_{Ev}\)", r"\(v-P_{E}v\)", 'repair: v pulled into the subscript'),
         ("component in E⊥.", r"component in \(E^{\perp}\).", 'markup')],
 10416: [(r"\(R^{2}\)", r"\(\mathbb{R}^{2}\)", BB)],
 10432: [(r"\(V2=F2^{6}, a\) six-dimensional", r"\(V_{2}=\mathbb{F}_{2}^{6}\), a six-dimensional", 'repair: span broken in an earlier markup round; subscript and blackboard F lost')],
 10457: [(r"\(x=110000, B(x,x)=1+1=0\) in F2.", r"\(x=110000\), \(B(x,x)=1+1=0\) in \(\mathbb{F}_{2}\).", BB + '; subscript lost')],
 10463: [(r"\(B(C0,Ce1)=1\), since Ce1 has", r"\(B(C0,Ce_{1})=1\), since \(Ce_{1}\) has", SUBS)],
 10471: [(r"form \(C^{64}\)", r"form \(\mathbb{C}^{64}\)", BB), (r"\to C\)", r"\to\mathbb{C}\)", BB)],
 10655: [("| F(state) | h(state) | h(F(state)) |", r"| \(F(\mathrm{state})\) | \(h(\mathrm{state})\) | \(h(F(\mathrm{state}))\) |", 'markup')],
 10885: [(r"\(+a\) \(e_{x}\)", r"\(+a e_{x}\)", 'markup'), (r"\(-a\) \(e_{x}\)", r"\(-a e_{x}\)", 'markup')],
 11256: [(r"\(R^{2}\)", r"\(\mathbb{R}^{2}\)", BB)],
 11358: [("the order x1,x2,x3.", r"the order \(x_{1},x_{2},x_{3}\).", SUBS)],
 11378: [("fixing x1 and x2 requires", r"fixing \(x_{1}\) and \(x_{2}\) requires", SUBS)],
 11493: [("scope {x1,x2,x3}.", r"scope \(\{x_{1},x_{2},x_{3}\}\).", SUBS)],
 11501: [("coordinates w1,w2,w3.", r"coordinates \(w_{1},w_{2},w_{3}\).", SUBS)],
 11533: [("Grouping (x1,x2,x3) as", r"Grouping \((x_{1},x_{2},x_{3})\) as", SUBS)],
 11695: [("Rotate θ2 to zero.", r"Rotate \(\theta_{2}\) to zero.", SUBS)],
 11892: [(r"\(fx(a)=u\), \(fx(b)=v\), and \(fx(c)=t\)", r"\(f_{x}(a)=u\), \(f_{x}(b)=v\), and \(f_{x}(c)=t\)", 'repair: subscript x lost')],
 12153: [(r"\(R^{2}\)", r"\(\mathbb{R}^{2}\)", BB)],
 12347: [("initial e0,", r"initial \(e_{0}\),", SUBS)],
 12386: [("sequence y0,...,yn,", r"sequence \(y_{0},\ldots,y_{n}\),", SUBS)],
 12611: [("Write x1,...,x6 in", r"Write \(x_{1},\ldots,x_{6}\) in", SUBS)],
 14055: [(r"\(I_{out} = I_{in} \cos^{2}\theta\)", r"\(I_{\mathrm{out}}=I_{\mathrm{in}}\cos^{2}\theta\)", 'markup')],
 14200: [("Nature Neuroscience 14,217–223(2011),", "Nature Neuroscience 14, 217–223 (2011),", SP)],
 14458: [(r"\(|0>=(1,0)^T\) and \(|1>=(0,1)^T\), and write \(|ij>=|i>\otimes|j>\)",
          r"\(|0\rangle=(1,0)^{T}\) and \(|1\rangle=(0,1)^{T}\), and write \(|ij\rangle=|i\rangle\otimes|j\rangle\)", KET)],
 14510: [(r"\(|00>\) and \(|11>\)", r"\(|00\rangle\) and \(|11\rangle\)", KET)],
 14512: [(r"exchanges \(|00>\) with \(|11>\)", r"exchanges \(|00\rangle\) with \(|11\rangle\)", KET),
         (r"\(|\Phi+>\)", r"\(|\Phi^{+}\rangle\)", KET),
         (r"on \(|00>\) and \(|11>\)", r"on \(|00\rangle\) and \(|11\rangle\)", KET)],
 14527: [(r"\(|\Phi+>\) and \(|\Phi->=(|00>-|11>)/\operatorname{sqrt}(2)\)",
          r"\(|\Phi^{+}\rangle\) and \(|\Phi^{-}\rangle=(|00\rangle-|11\rangle)/\sqrt{2}\)", KET + '; sqrt written as a word')],
 15090: [(r"\(r_{*}=sqrt(\mu/g)\)", r"\(r_{*}=\sqrt{\mu/g}\)", 'repair: sqrt written as a word')],
 15244: [(r"\(r_{*}=sqrt(\mu/g)\)", r"\(r_{*}=\sqrt{\mu/g}\)", 'repair: sqrt written as a word')],
 15436: [(r"min_{m\in \mathbb{Z}}", r"\min_{m\in\mathbb{Z}}", 'markup')],
 15469: [(r"\(\nu_{i} = lim_{t→∞}\)[\(\theta_{i}(t)-\theta_{i}(0)]/t\)", r"\(\nu_{i}=\lim_{t\to\infty}[\theta_{i}(t)-\theta_{i}(0)]/t\)", 'markup')],
 15615: [("Replace K sin α by", r"Replace \(K\sin\alpha\) by", 'markup'),
         (r"\(H(\theta_{2} − \theta_{1})\)", r"\(H(\theta_{2}-\theta_{1})\)", 'markup'),
         (r"\(H(\theta_{1} − \theta_{2})\)", r"\(H(\theta_{1}-\theta_{2})\)", 'markup')],
 16202: [(r"Pre_{K}(V_{n})", r"\operatorname{Pre}_{K}(V_{n})", 'markup')],
 16992: [(r"Work\(=\{g\}\) and Departure\(=\{e\}\)", r"\(\mathrm{Work}=\{g\}\) and \(\mathrm{Departure}=\{e\}\)", 'markup')],
 17406: [(r"\(\Phi(A)=(\chi_{A}(a)\),\(\chi_{A}(b)\),\(\chi_{A}(c)\),\(\chi_{A}(d))\)", r"\(\Phi(A)=(\chi_{A}(a),\chi_{A}(b),\chi_{A}(c),\chi_{A}(d))\)", 'markup')],
 17444: [(r"\(N_{X}(N_{X}(A))=A, A\cap N_{X}(A)=\varnothing\)", r"\(N_{X}(N_{X}(A))=A\), \(A\cap N_{X}(A)=\varnothing\)", 'markup')],
 17708: [(r"\(10.1016/S0019-9958(65)90241-X\)", "10.1016/S0019-9958(65)90241-X", DOI)],
 17914: [(r"\(a=0.2,b=0.8, U=0.6,V=0\),while", r"\(a=0.2\), \(b=0.8\), \(U=0.6\), \(V=0\), while", SP)],
 18012: [("Thus ⟨v,u⟩ is the complex conjugate of ⟨u,v⟩, and ⟨v,v⟩ is", r"Thus \(\langle v,u\rangle\) is the complex conjugate of \(\langle u,v\rangle\), and \(\langle v,v\rangle\) is", 'markup'),
         ("⟨u,av+bw⟩=a⟨u,v⟩+b⟨u,w⟩.", r"\(\langle u,av+bw\rangle=a\langle u,v\rangle+b\langle u,w\rangle\).", 'markup')],
 18065: [(r"In \(C^{3}\)", r"In \(\mathbb{C}^{3}\)", BB), (r"\(e_{1}\),\(e_{2}\)", r"\(e_{1},e_{2}\)", 'markup'),
         (r"Only in \(C^{2}\)", r"Only in \(\mathbb{C}^{2}\)", BB)],
 18309: [(r"\(E^{\perp}=span|1⟩\)", r"\(E^{\perp}=\operatorname{span}|1\rangle\)", 'markup')],
 18493: [("Mathematics 37(4)(1936),823–843.", "Mathematics 37(4) (1936), 823–843.", SP), ("here;no complete", "here; no complete", SP)],
 18495: [("Chapter 3,“Foundations II: Measurement and Evolution,”updated", "Chapter 3, “Foundations II: Measurement and Evolution,” updated", SP)],
 18602: [(r"\(-\operatorname{tr}(\rho_{A}\) \(log_{2}\rho_A)=1\)", r"\(-\operatorname{tr}(\rho_{A}\log_{2}\rho_{A})=1\)", 'markup')],
 18986: [(r"b0,…,\(b_{n−1}\)", r"\(b_{0},\ldots,b_{n-1}\)", SUBS)],
 19017: [(r"the interval\([-T,T]\). A window from\(-T-1\) through", r"the interval \([-T,T]\). A window from \(-T-1\) through", SP)],
 19083: [("series 2,42(1936–37),230–265.", "series 2, 42 (1936–37), 230–265.", SP)],
 19319: [(r"approximated \(within2^{−m}\) in time", r"approximated within \(2^{-m}\) in time", 'repair: a word set as mathematics; space lost')],
 19352: [("Development 17(6)(1973),525–532.", "Development 17(6) (1973), 525–532.", SP)],
 19354: [("Computing 26(5)(1997),1411–1473.", "Computing 26(5) (1997), 1411–1473.", SP), ("construction,63-page", "construction, 63-page", SP)],
 19505: [(r"is 4, \(since2^4\)≡1 mod 15 and", r"is 4, since \(2^{4}\equiv1 \pmod{15}\) and", 'repair: a word set as mathematics; space lost')],
 19507: [(r"Use \(a16-s\)tate first register", "Use a 16-state first register", 'repair: text set as mathematics; space lost')],
 19567: [(r"because\(2^{2}\) \(mod15=4\)", r"because \(2^{2}\bmod 15=4\)", SP), (r"because\(2^{4}\) \(mod15=1\)", r"because \(2^{4}\bmod 15=1\)", SP)],
 19571: [(r"the \(value2^{r/2}=4\) is", r"the value \(2^{r/2}=4\) is", 'repair: a word set as mathematics; space lost')],
 19617: [("9605034v1,23 May 1996", "9605034v1, 23 May 1996", SP)],
 19619: [("9508027v2,25 January 1996", "9508027v2, 25 January 1996", SP)],
 19621: [("version 6,27 August 2026", "version 6, 27 August 2026", SP)],
 19702: [(r"\(n=\)⌈\(\log_{2}(M+1)\)⌉", r"\(n=\lceil\log_{2}(M+1)\rceil\)", 'markup')],
 19729: [("complexity Θ(N).", r"complexity \(\Theta(N)\).", 'markup')],
 19747: [("complexity Θ(√N).", r"complexity \(\Theta(\sqrt{N})\).", 'markup')],
 19761: [(r"\(O(T2^q)\)", r"\(O(T\,2^{q})\)", 'markup')],
 19785: [(r"Schmidt \(rank2^m\).", r"Schmidt rank \(2^{m}\).", 'repair: a word set as mathematics; space lost')],
 19858: [("0804.3401v1,21 April", "0804.3401v1, 21 April", SP)],
 19860: [("0406196v5,18 June", "0406196v5, 18 June", SP)],
 19862: [("9701001v1,1 January", "9701001v1, 1 January", SP)],
 19864: [("§§13.2,20.2–20.3", "§§13.2, 20.2–20.3", SP)],
 20035: [(r"\(R(u)=span|\psi_{u}⟩\)", r"\(R(u)=\operatorname{span}|\psi_{u}\rangle\)", 'markup'), (r"R(1/2)^^{\perp}", r"R(1/2)^{\perp}", 'markup')],
 20146: [(r"\(k_{e}\) \(q_{i}\)", r"\(k_{e}q_{i}\)", 'markup')],
 20224: [(r"\(k_{e}\) \(q/a\) and field by \(k_{e}\) \(q/a^{2}\)", r"\(k_{e}q/a\) and field by \(k_{e}q/a^{2}\)", 'markup')],
 20239: [(r"At\(+a\) \(e_{x}\),", r"At \(+a e_{x}\),", SP),
         (r"\(F_{+}=-k_{e}\) \(q^{2}\) \(e_{x}/(4a^{2})\)", r"\(F_{+}=-k_{e}q^{2}e_{x}/(4a^{2})\)", 'markup'),
         (r"At\(-a\) \(e_{x}\),", r"At \(-a e_{x}\),", SP)],
 20326: [(r"\(F_{parallel} = F_{1←2}\cdot\hat{d} = k_{e}\) \(q_{1}q_{2}/r^{2}\)", r"\(F_{\parallel}=F_{1\leftarrow2}\cdot\hat{d}=k_{e}q_{1}q_{2}/r^{2}\)", 'repair: backslash of \\parallel lost'),
         (r"\(F_{x} = F_{parallel}(\hat{d})_x\)", r"\(F_{x}=F_{\parallel}(\hat{d})_{x}\)", 'repair: backslash of \\parallel lost')],
 20361: [(r"\(F_{i}^total=0\)", r"\(F_{i}^{\mathrm{total}}=0\)", 'markup')],
 20442: [(r"\(S=diag(-1,1,1)\)", r"\(S=\operatorname{diag}(-1,1,1)\)", 'markup')],
 20500: [(r"\(p_{i} = m_{i}\) \(v_{i}\)", r"\(p_{i}=m_{i}v_{i}\)", 'markup'), (r"\(F_{i}^ext\)", r"\(F_{i}^{\mathrm{ext}}\)", 'markup')],
 20626: [(r"\(U(r_{1},…,r_{N}\))", r"\(U(r_{1},\ldots,r_{N})\)", 'markup'),
         (r"\(F_{i}^cons=-∇_i\) U", r"\(F_{i}^{\mathrm{cons}}=-\nabla_{i}U\)", 'markup'),
         (r"\(F_{i}^other\)", r"\(F_{i}^{\mathrm{other}}\)", 'markup')],
 20772: [(r"\(q_{\varepsilon} = q_{*+\varepsilon}\eta\)", r"\(q_{\varepsilon}=q_{*}+\varepsilon\eta\)", 'repair: plus sign pulled into the subscript'),
         (r"\(\delta S[q_{*}\);\(\eta]=(d/d\varepsilon)S[q_{ε}]\)", r"\(\delta S[q_{*};\eta]=(d/d\varepsilon)S[q_{\varepsilon}]\)", 'markup')],
 21006: [(r"\(\kappa=k_{e}\) \(e^{2}=e^{2}/(4\pi\varepsilon_{0})>0\)", r"\(\kappa=k_{e}e^{2}=e^{2}/(4\pi\varepsilon_{0})>0\)", 'markup'),
         (r"\(J\cdot m\)", "J·m", 'repair: units set as mathematics')],
 21035: [(r"\(L^{2}(R^{3})\)", r"\(L^{2}(\mathbb{R}^{3})\)", BB), (r"\(m^{−3/2}\)", r"\(\mathrm{m}^{-3/2}\)", 'markup')],
 22025: [(r"\(\theta''+(g/\ell)sin\theta=0\)", r"\(\theta''+(g/\ell)\sin\theta=0\)", 'markup'),
         ("Replacing sinθ by θ", r"Replacing \(\sin\theta\) by \(\theta\)", 'markup'),
         (r"\(\omega\approx√(g/\ell\))", r"\(\omega\approx\sqrt{g/\ell}\)", 'markup')],
 22470: [(r"atan2(\(Q_{det}\),\(I_{det}\))", r"\(\operatorname{atan2}(Q_{\mathrm{det}},I_{\mathrm{det}})\)", 'markup')],
 22646: [("contribution m²,", r"contribution \(m^{2}\),", 'markup')],
 23009: [(r"\(K_{R}(T_{c}⁻)\)", r"\(K_{R}(T_{c}^{-})\)", 'markup')],
 23727: [("notes 50,54 and 79–83", "notes 50, 54 and 79–83", SP)],
 23741: [("Härtel,1885", "Härtel, 1885", SP)],
 23797: [(r"\(C4=60\)", r"\(\mathrm{C4}=60\)", 'markup')],
 23828: [(r"\(D4\to E4\)", r"\(\mathrm{D4}\to\mathrm{E4}\)", 'markup'), (r"\(A4\to D5\)", r"\(\mathrm{A4}\to\mathrm{D5}\)", 'markup'),
         (r"\(E4\to F4\)", r"\(\mathrm{E4}\to\mathrm{F4}\)", 'markup')],
 23915: [("Härtel,1885", "Härtel, 1885", SP)],
 23934: [(r"\(C4=60\)", r"\(\mathrm{C4}=60\)", 'markup')],
 23968: [(r"\(D4=0, E4=1, F4=2, G4=3\) and \(A4=4\)", r"\(\mathrm{D4}=0\), \(\mathrm{E4}=1\), \(\mathrm{F4}=2\), \(\mathrm{G4}=3\) and \(\mathrm{A4}=4\)", 'markup')],
 23988: [(r"\(D4=62\) with \(A4=69\)", r"\(\mathrm{D4}=62\) with \(\mathrm{A4}=69\)", 'markup')],
 24085: [("Härtel,1885", "Härtel, 1885", SP)],
 24120: [("Minor third,3 semitones", "Minor third, 3 semitones", SP)],
 24121: [("Minor tenth,15 semitones", "Minor tenth, 15 semitones", SP)],
 24122: [("Minor ninth,13 semitones", "Minor ninth, 13 semitones", SP)],
 24123: [("Major sixth,9 semitones", "Major sixth, 9 semitones", SP)],
 24124: [("Octave,12 semitones", "Octave, 12 semitones", SP)],
 24125: [("Major third,4 semitones", "Major third, 4 semitones", SP)],
 24129: [(r"\(C4=60\)", r"\(\mathrm{C4}=60\)", 'markup')],
 24141: [(r"The A3 begins at \(u=1, B3\) at \(u=1\)½ and C4 at \(u=2\). B3 occupies the interval[1½,2),",
          r"The A3 begins at \(u=1\), B3 at \(u=1\tfrac{1}{2}\) and C4 at \(u=2\). B3 occupies the interval \([1\tfrac{1}{2},2)\),",
          'repair: span broken in an earlier markup round; space lost')],
 24275: [("America 94(3),1218–1228(1993).", "America 94(3), 1218–1228 (1993).", SP)],
 24359: [("\\(\\beta\u0307(t)\\sin(\\omega_m t)\\)", r"\(\dot{\beta}(t)\sin(\omega_m t)\)", 'repair: dot accent misplaced')],
 24387: [(r"\(0.5/\sqrt{[}1+(330/440)^{2}]=0.400\)", r"\(0.5/\sqrt{1+(330/440)^{2}}=0.400\)", 'repair: brackets under the root')],
 24388: [(r"\(0.5/\sqrt{[}1+(550/440)^{2}]\approx0.312\)", r"\(0.5/\sqrt{1+(550/440)^{2}}\approx0.312\)", 'repair: brackets under the root')],
 24396: [("using m₀ for mass", r"using \(m_{0}\) for mass", 'markup'),
         (r"\(\omega_{0}=√(k/m_{0})\)", r"\(\omega_{0}=\sqrt{k/m_{0}}\)", 'markup'),
         (r"\(Q=1/(2\zeta)=√(m_{0}k)/c\)", r"\(Q=1/(2\zeta)=\sqrt{m_{0}k}/c\)", 'markup')],
 24447: [("The discrete impulse δ[n] is", r"The discrete impulse \(\delta[n]\) is", 'markup'),
         ("scaled by 1,g,g²,…,", r"scaled by \(1,g,g^{2},\ldots\),", 'markup')],
 24648: [(r"\(C^{2}=id\)", r"\(C^{2}=\mathrm{id}\)", 'markup')],
 24650: [("lengths 1,2,3,or 6.", "lengths 1, 2, 3, or 6.", SP)],
 24732: [(r"F_{m⊕n}(x)", r"F_{m\oplus n}(x)", 'markup')],
 24763: [(r"\(F_{e}_{1}\)", r"\(F_{e_{1}}\)", 'repair: subscript joined to the marked name')],
 28675: [(r"\(H(a,b)=\)whole\((a+b)\), with output sort consisting of records whole(s) for real s.",
          r"\(H(a,b)=\mathrm{whole}(a+b)\), with output sort consisting of records \(\mathrm{whole}(s)\) for real s.", 'markup')],
 28712: [(r"Stock\(\times\)Request\(\to\)Outcome", r"\(\mathrm{Stock}\times\mathrm{Request}\to\mathrm{Outcome}\)", 'markup')],
 28744: [(r"Stock\(\times\)Request and", r"\(\mathrm{Stock}\times\mathrm{Request}\) and", 'markup')],
 28790: [(r"G:Request\(\times\)Stock\(\to\)Outcome, for example by G(request(r),stock\((s))=F(\)stock(s),request(r)).",
          r"\(G:\mathrm{Request}\times\mathrm{Stock}\to\mathrm{Outcome}\), for example by \(G(\mathrm{request}(r),\mathrm{stock}(s))=F(\mathrm{stock}(s),\mathrm{request}(r))\).", 'markup')],
 29085: [("initial state s₀,", r"initial state \(s_{0}\),", 'markup')],
 29167: [(r"\(h_{0}(x)=^{*}\)", r"\(h_{0}(x)=\ast\)", 'markup')],
 29277: [(r"\(a(t)=\)At and", r"\(a(t)=At\) and", 'markup')],
 29544: [("predictions m₁ and m₂ with", r"predictions \(m_{1}\) and \(m_{2}\) with", 'markup')],
 31422: [(r"\(h^{2}=id\)", r"\(h^{2}=\mathrm{id}\)", 'markup')],
 31938: [("Rᵒᵖ(y,x) holds", r"\(R^{\mathrm{op}}(y,x)\) holds", 'markup')],
 31943: [(r"(Rᵒᵖ)ᵒᵖ\(=R\)", r"\((R^{\mathrm{op}})^{\mathrm{op}}=R\)", 'markup')],
 32122: [("| x⊕y on bits | XOR, or addition in 𝔽₂ |", r"| \(x\oplus y\) on bits | XOR, or addition in \(\mathbb{F}_{2}\) |", 'markup')],
 32310: [(r"𝔽\(_{2}\)", r"\(\mathbb{F}_{2}\)", 'markup')],
 32351: [(r"𝔽\(_{2}\)", r"\(\mathbb{F}_{2}\)", 'markup')],
 32611: [(r"Rᵒᵖ\((y,x)\Leftrightarrow R(x,y)\)", r"\(R^{\mathrm{op}}(y,x)\Leftrightarrow R(x,y)\)", 'markup')],
 33085: [("vector space 𝔽₂⁶,", r"vector space \(\mathbb{F}_{2}^{6}\),", 'markup')],
 33207: [(r"Fₐ\((e)=-ae\) on ℝ,", r"\(F_{a}(e)=-ae\) on \(\mathbb{R}\),", 'markup')],
 33469: [(r"\(B\setminus A, A\cap B\)", r"\(B\setminus A\), \(A\cap B\)", 'markup')],
 33584: [(r"\(\operatorname{Inv}^{2}=id\)", r"\(\operatorname{Inv}^{2}=\mathrm{id}\)", 'markup')],
 33646: [(r"\(e_{n+}_{1}=(1-k)e_{n}\) on ℝ,", r"\(e_{n+1}=(1-k)e_{n}\) on \(\mathbb{R}\),", 'repair: subscript n+1 broken in an earlier markup round')],
 34108: [(r"\(f^{2}=id\)", r"\(f^{2}=\mathrm{id}\)", 'markup')],
 34237: [(r"with ⟨u,\(-u\rangle=-\|u\|^{2}\neq0\)", r"with \(\langle u,-u\rangle=-\|u\|^{2}\neq0\)", 'markup')],
}

# Bibliography (Appendix J, J.5.1), checked against the sources on 2026-11-19.
O[34378] = [("| Terence Parsons, “The Traditional Square of Opposition,” Stanford Encyclopedia of Philosophy |",
             "| Terence Parsons and Graziana Ciola, “The Traditional Square of Opposition,” Stanford Encyclopedia of Philosophy (first published 1997; substantive revision 2025) |",
             'repair: the entry now has two authors and was revised on 19 May 2025')]
O[34380] = [("https://libra.unine.ch/entities/publication/e0a976e3-ed71-4c17-aeee-4370e4ea718c",
             "https://doi.org/10.35662/unine-thesis-2116",
             'repair: the thesis has a DOI, which resolves to the same record')]

# Second look (founder: "finish without any qualification"): named functions outside markup,
# brackets wrapped around marked pieces, primes left outside, and two small text faults.
SKIP[17731] = {'Min/max'}
_more = {
 10190: [("Because log ε tends", r"Because \(\log\varepsilon\) tends", 'markup')],
 10382: [("In C viewed over R with product Re(ūv), 1 and i are orthogonal. As vectors over C they",
          r"In \(\mathbb{C}\) viewed over \(\mathbb{R}\) with product \(\operatorname{Re}(\bar{u}v)\), \(1\) and \(i\) are orthogonal. As vectors over \(\mathbb{C}\) they", BB)],
 11916: [("outlet bound min(γ,σ).", r"outlet bound \(\min(\gamma,\sigma)\).", 'markup')],
 13068: [("work modulo 2π.", r"work modulo \(2\pi\).", 'markup')],
 13080: [("| sign(cos θ) |", r"| \(\operatorname{sign}(\cos\theta)\) |", 'markup')],
 13083: [("| exp(iθ) |", r"| \(\exp(i\theta)\) |", 'markup')],
 13278: [(r"| \(H(X_{3}\) \mid \(X_{1}\),\(X_{2})\) |", r"| \(H(X_{3}\mid X_{1},X_{2})\) |", 'markup')],
 13324: [("A probability Pr(A) weights", r"A probability \(\Pr(A)\) weights", 'markup')],
 14477: [("expectation tr(ρO), and an outcome projector P has probability tr(ρP).",
          r"expectation \(\operatorname{tr}(\rho O)\), and an outcome projector P has probability \(\operatorname{tr}(\rho P)\).", 'markup')],
 15688: [("by exp(imα) and", r"by \(\exp(im\alpha)\) and", 'markup')],
 18081: [(r"\(P_{M}†=P_{M}\)", r"\(P_{M}^{\dagger}=P_{M}\)", 'markup'),
         (r"\(P_{Mv}\) and \((I-P_{M})v\)", r"\(P_{M}v\) and \((I-P_{M})v\)", 'repair: v pulled into the subscript'),
         (r"\(||v||^{2}\)", r"\(\|v\|^{2}\)", 'markup')],
 18177: [("probabilities are tr(ρP).", r"probabilities are \(\operatorname{tr}(\rho P)\).", 'markup')],
 18365: [(r"\(f=P_{Ef}+(I-P_{E})f\)", r"\(f=P_{E}f+(I-P_{E})f\)", 'repair: f pulled into the subscript'),
         (r"both f and \(P_{Ef}\) belong", r"both f and \(P_{E}f\) belong", 'repair: f pulled into the subscript')],
 18477: [("probability is tr(ρK),", r"probability is \(\operatorname{tr}(\rho K)\),", 'markup')],
 19376: [("amplitude 1;1/2 and", "amplitude 1; 1/2 and", SP)],
 22187: [(r"\nu_{P²})]", r"\nu_{P}^{2})]", 'repair: square pulled into the subscript'),
         (r"B has units \(N\cdot m\).", "B has units N·m.", 'repair: units set as mathematics')],
 24273: [("Existing 85 supplies", "Existing note 85 supplies", 'repair: the word "note" lost, as the other eleven citations show'),
         ("Existing 87 is", "Existing note 87 is", 'repair: the word "note" lost, as the other eleven citations show')],
 28316: [(r"\(h(s_{n})=1. A\) single", r"\(h(s_{n})=1\). A single", 'markup')],
 32170: [("| Probability Pr(E) |", r"| Probability \(\Pr(E)\) |", 'markup')],
}
for _n, _v in _more.items():
    O.setdefault(_n, []).extend(_v)
O[32186] = O.get(32186, []) + [("Pr(E∣F) requires", r"\(\Pr(E\mid F)\) requires", 'markup')]
O[32997] = O.get(32997, []) + [("has gcd(6,k) cycles", r"has \(\gcd(6,k)\) cycles", 'markup')]

# Found by compiling the book here with its own pipeline (XeLaTeX, STIX Two Math):
# accents typed as combining marks or as words lose their accent in print.
ACC = 'repair: accent typed as a combining mark, which the maths font cannot place'
ACW = 'repair: accent written as the word "dot" in a subscript'
_acc = {
 16342: [("\\(x\u0308=\\omega_{0}^{2}(x-p)+a_{ext}\\)", r"\(\ddot{x}=\omega_{0}^{2}(x-p)+a_{\mathrm{ext}}\)", ACC),
         (r"\(d=a_{ext}/\omega_{0}\)", r"\(d=a_{\mathrm{ext}}/\omega_{0}\)", 'markup')],
 16463: [("\\(m_{I}=R-|\\xi\u0302|-\\varepsilon\\)", r"\(m_{I}=R-|\hat{\xi}|-\varepsilon\)", ACC)],
 16585: [("\\(I_{t}=[\\xi\u0302-w(t),\\xi\u0302+w(t)]\\)", r"\(I_{t}=[\hat{\xi}-w(t),\hat{\xi}+w(t)]\)", ACC)],
 16621: [("\\(H_{A}=A-|\\xi\u0302|\\)", r"\(H_{A}=A-|\hat{\xi}|\)", ACC)],
 16696: [("\\(c(t)=p_{0}+(\\xi\u0302-p_{0})e^{\\omega_{0}t}\\)", r"\(c(t)=p_{0}+(\hat{\xi}-p_{0})e^{\omega_{0}t}\)", ACC)],
 16698: [("\\(\\xi\u0302e^{\\omega_{0}t}\\)", r"\(\hat{\xi}e^{\omega_{0}t}\)", ACC)],
 22359: [("\\(P\u0304_{max}=F_{d}^{2}/(2c)\\)", r"\(\bar{P}_{\max}=F_{d}^{2}/(2c)\)", ACC)],
 22825: [("\\(X\u0302=X/X_{ref}\\)", r"\(\hat{X}=X/X_{\mathrm{ref}}\)", ACC)],
 22933: [("\\(\\prod A\u0304_i^(w_{i}\\))", r"\(\prod\bar{A}_{i}^{w_{i}}\)", ACC + '; exponent broken in an earlier markup round')],
 22996: [("\\(K\u0303=(\\pi/2)K_{R}\\)", r"\(\tilde{K}=(\pi/2)K_{R}\)", ACC)],
 24298: [("\\(\\varphi\u0307=\\omega_{c} + k_{f}\\) m |", r"\(\dot{\varphi}=\omega_{c}+k_{f}m\) |", ACC)],
 28535: [("\\(\u0177=y(1+f)\\)", r"\(\hat{y}=y(1+f)\)", ACC)],
 15455: [(r"\(\theta_{1_{dot}}=\Omega+\dot{\Delta}/2\) and \(\theta_{2_{dot}}=\Omega-\dot{\Delta}/2\)",
          r"\(\dot{\theta}_{1}=\Omega+\dot{\Delta}/2\) and \(\dot{\theta}_{2}=\Omega-\dot{\Delta}/2\)", ACW)],
 15504: [(r"\(\theta_{1_{dot}}=1.6-0.3=1.3\) and \(\theta_{2_{dot}}=1.0+0.3=1.3\)",
          r"\(\dot{\theta}_{1}=1.6-0.3=1.3\) and \(\dot{\theta}_{2}=1.0+0.3=1.3\)", ACW)],
 20827: [(r"\(K+U=m\) \(x_{dot}^{2}/2+kx^{2}/2\)", r"\(K+U=m\dot{x}^{2}/2+kx^{2}/2\)", ACW + '; span broken in an earlier markup round')],
 20938: [(r"rate c \(x_{dot}^{2}\)", r"rate \(c\dot{x}^{2}\)", ACW)],
}
for _n, _v in _acc.items():
    O.setdefault(_n, []).extend(_v)
O.setdefault(16545, []).append((r"\(\xi=x+x_{dot}/\omega_{0}\)", r"\(\xi=x+\dot{x}/\omega_{0}\)", ACW))
O.setdefault(20964, []).append((r"| \(E_{loss}=∫c\) \(x_{dot}^{2}dt\) |", r"| \(E_{\mathrm{loss}}=\int c\dot{x}^{2}\,dt\) |", ACW + '; span broken in an earlier markup round'))

# Units typed inside formulas move out as upright text (the book's own convention).
UNIT_LINES = {16017, 16031, 16494, 16641, 20561, 20563, 21418, 21606, 21608, 21610, 22144, 22419,
              22429, 22431, 23257, 23323, 23356, 23439, 23481, 24480}

# Letters pulled into a subscript in an earlier markup round.
PULL = 'repair: letter pulled into the subscript'
_pull = {
 17122: [(r"\(b_{i2}^i\)", r"\(b_{i}2^{i}\)", PULL)],
 18631: [(r"\((I+r_{xX} + r_{yY} + r_{zZ})/2\)", r"\((I+r_{x}X+r_{y}Y+r_{z}Z)/2\)", PULL),
         ("gives |r|≤1,", r"gives \(|r|\leq1\),", 'markup')],
 18678: [(r"\(\sigma_{a} = a_{xX} + a_{yY} + a_{zZ}\)", r"\(\sigma_{a}=a_{x}X+a_{y}Y+a_{z}Z\)", PULL)],
 20711: [(r"\(\Delta p=G_{pL}\)", r"\(\Delta p=G_{p}L\)", PULL)],
 20951: [(r"\(g_{nN}=0\)", r"\(g_{n}N=0\)", PULL), (r"\mu_{fN}", r"\mu_{f}N", PULL)],
 21094: [(r"\(\psi_{aH}\)", r"\(\psi_{a_H}\)", 'repair: subscript H lost (compare the next paragraph)')],
 21096: [(r"\(∇^{2}e^(-r/a)=(a^{-2}-2/(ar))e^{-r/a}\)", r"\(\nabla^{2}e^{-r/a}=(a^{-2}-2/(ar))e^{-r/a}\)", 'repair: exponent broken in an earlier markup round'),
         (r"E_{1}\psi_{aH}", r"E_{1}\psi_{a_H}", 'repair: subscript H lost')],
 21392: [(r"\(\Delta p=G_{pL}\)", r"\(\Delta p=G_{p}L\)", PULL)],
 21396: [(r"\partial_{xU}(y)", r"\partial_{x}U(y)", PULL)],
 21443: [(r"\rho\partial_{tU}", r"\rho\partial_{t}U", PULL)],
 21502: [(r"\partial_{tF}", r"\partial_{t}F", PULL)],
 21508: [(r"\partial_{xp}", r"\partial_{x}p", PULL), (r"\(\Delta p=G_{pL}\)", r"\(\Delta p=G_{p}L\)", PULL)],
 21539: [(r"\(U'=-G_{py}/\mu\)", r"\(U'=-G_{p}y/\mu\)", PULL), (r"\mu U'=-G_{py}", r"\mu U'=-G_{p}y", PULL)],
 21541: [(r"\(\tau_{xy}(h)=-G_{ph}\)", r"\(\tau_{xy}(h)=-G_{p}h\)", PULL), (r"\(-\tau_{xy}(-h)=-G_{ph}\)", r"\(-\tau_{xy}(-h)=-G_{p}h\)", PULL)],
 21608: [(r"\(G_{ph}=10^{-3}\)", r"\(G_{p}h=10^{-3}\)", PULL)],
 22130: [(r"\omega_{nt}", r"\omega_{n}t", PULL)],
 22174: [(r"\(\omega=c_{wk}\)", r"\(\omega=c_{w}k\)", PULL)],
 24357: [(r"k_{fm}(t)", r"k_{f}m(t)", PULL)],
 33830: [(r"-2k_{eq}/a^{2}", r"-2k_{e}q/a^{2}", PULL)],
 21418: [(r"\(U_{0}=5\times10^{-4} m/s=0.5\) mm/s", r"\(U_{0}=5\times10^{-4}\) m/s = 0.5 mm/s", 'repair: units set as mathematics')],
 32192: [(r"\(2 m=200\) cm", "2 m=200 cm", 'repair: a unit equation set as mathematics')],
}
for _n, _v in _pull.items():
    O.setdefault(_n, []).extend(_v)

# Found next: squares pulled into subscripts, Unicode scripts inside formulas, set braces not escaped.
SQS = 'repair: square pulled into the subscript'
UNI = 'repair: a Unicode superscript or subscript inside a formula'
SET = 'repair: set braces not escaped, so they do not print'
_more2 = {
 22431: [(r"\(\Omega_{A^{2}}=-0.28\) s⁻²", r"\(\Omega_{A}^{2}=-0.28\) s⁻²", SQS)],
 32748: [(r"\rho_{K^{2}}=id", r"\rho_{K}^{2}=\mathrm{id}", SQS)],
 17660: [(r"\(\mu_{F²}\)", r"\(\mu_{F}^{2}\)", SQS)],
 22074: [(r"\(\omega_{n²}\)", r"\(\omega_{n}^{2}\)", SQS)],
 9500: [(r"\(T⁶=\mathrm{id}_{H}\)", r"\(T^{6}=\mathrm{id}_{H}\)", UNI)],
 16885: [(r"\(J_{T}=∫_{0}ᵀu(t)^{2}dt\)", r"\(J_{T}=\int_{0}^{T}u(t)^{2}\,dt\)", UNI)],
 21610: [(r"\times10⁻⁷\) W", r"\times10^{-7}\) W", UNI)],
 24722: [(r"\(x=(x_{1},…,x₆)\in\mathcal H={0,1}⁶\)", r"\(x=(x_{1},\ldots,x_{6})\in\mathcal{H}=\{0,1\}^{6}\)", UNI + '; ' + SET[len('repair: '):])],
 11030: [(r"\(R_{k}={(u,v):(u,k,v)\in R}\)", r"\(R_{k}=\{(u,v):(u,k,v)\in R\}\)", SET)],
 13688: [(r"\(X_{0}={u,v,w}\)", r"\(X_{0}=\{u,v,w\}\)", SET)],
}
for _n, _v in _more2.items():
    O.setdefault(_n, []).extend(_v)
O.setdefault(22154, []).append((r"\(2.5\times10^{-5}\pi^{2} J\)", r"\(2.5\times10^{-5}\pi^{2}\) J", 'repair: units set as mathematics'))
