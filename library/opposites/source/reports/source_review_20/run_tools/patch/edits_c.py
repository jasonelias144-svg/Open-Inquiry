# Revision 20 hand edits, part C: READ_LOG_20 rows 27 to 43, and G1 of the Revision 19 review.
# (Master 19 final line, old, new, count of old on that line at the time of the edit, row)
# Row 31 (Appendix F's K) and row 44 (ln to log) are rule passes in make20.py; row 34 (callouts)
# is generated in make20.py from the note positions and checked there.
EDITS = [
    (16042, r"\(|S|^{2}=3+2\Sigma_{i<j}\cos(\theta_{i} - \theta_{j})\)", r"\(|S|^{2}=3+2\sum_{i<j}\cos(\theta_{i} - \theta_{j})\)", 1, 27),
    (16101, r"is \(3\Sigma \eta_j^{2}\).", r"is \(3\sum_j\eta_j^{2}\).", 1, 27),
    (16266, r"\mathcal C=\left\{(x,v):", r"C=\left\{(x,v):", 1, 28),
    (24561, r"Here the candidate carrier \(K\) and", r"Here the candidate carrier \(\mathcal K\) and", 1, 29),
    (21928, r"The units of \(D[U]\) are", r"The units of \(\mathcal D[U]\) are", 1, 30),
    (21965, r"The dissipation is \(D[U]=(2/3)\times10^{-6}\)", r"The dissipation is \(\mathcal D[U]=(2/3)\times10^{-6}\)", 1, 30),
    (22005, r"The minimum value is \(D_{\min}=3\mu J^{2}/(2h^{3})\).", r"The minimum value is \(\mathcal D_{\min}=3\mu J^{2}/(2h^{3})\).", 1, 30),
    (22018, r"\(\langle U,\eta\rangle_D=0\)", r"\(\langle U,\eta\rangle_{\mathcal D}=0\)", 1, 30),
    (31307, r"where \(D[U]=\mu\int(U')^{2}\,dy\).", r"where \(\mathcal D[U]=\mu\int(U')^{2}\,dy\).", 1, 30),
    (31317, r"cost \(J[v]=\int_{0}^{T}\dot{v}^{2}\,dt\).", r"cost \(\mathcal J[v]=\int_{0}^{T}\dot{v}^{2}\,dt\).", 1, 30),
    (16950, r"history on \([-\tau_{a}\),0] is needed.", r"history on \([-\tau_{a},0]\) is needed.", 1, 32),
    (19577, r"on \(n=0\),1,… satisfies", r"on \(n=0,1,\ldots\) satisfies", 1, 32),
    (19607, r"readout {\(P_{y}\)} with", r"readout \(\{P_{y}\}\) with", 1, 32),
    (32561, r"basis {\(e_{j}\)},", r"basis \(\{e_{j}\}\),", 1, 32),
    # row 33: probability written \Pr, as in the book's other probability expressions
    (11340, r"\(P(X=0,Y=0)=1/2\), whereas \(P(X=0)P(Y=0)=1/4\)", r"\(\Pr(X=0,Y=0)=1/2\), whereas \(\Pr(X=0)\Pr(Y=0)=1/4\)", 1, 33),
    (18917, r"| \(P(+,+)\) | \(P(+,-)\) | \(P(-,+)\) | \(P(-,-)\) |", r"| \(\Pr(+,+)\) | \(\Pr(+,-)\) | \(\Pr(-,+)\) | \(\Pr(-,-)\) |", 1, 33),
    (18990, r"P(s,t\mid a,b)=\frac{1-st\,a\cdot b}{4},", r"\Pr(s,t\mid a,b)=\frac{1-st\,a\cdot b}{4},", 1, 33),
    (18992, r"E(a,b)=\sum_{s,t}stP(s,t\mid a,b)=-a\cdot b.", r"E(a,b)=\sum_{s,t}st\,\Pr(s,t\mid a,b)=-a\cdot b.", 1, 33),
    (19073, r"P(s,t\mid x,y)", r"\Pr(s,t\mid x,y)", 1, 33),
    # the local responses: the arguments say whose response each is (A's outcome s at setting x,
    # B's outcome t at setting y), as in the Bell literature; P_A is a projector in these chapters
    (19075, r"P_A(s\mid x,\lambda)P_B(t\mid y,\lambda).", r"\Pr(s\mid x,\lambda)\,\Pr(t\mid y,\lambda).", 1, 33),
    (32614, r"| \(P\) | Predicate; probability notation; projector | An event, a truth-valued expression, and a linear operator require different arguments |",
            r"| \(P\) | Predicate; projector | A truth-valued expression and a linear operator require different arguments |", 1, 33),
    (18235, r"Pattern \(A\): \((0.2,0.2,0.8,0.8)\).", r"Pattern A: \((0.2,0.2,0.8,0.8)\).", 1, 35),
    (18237, r"Pattern \(B\): \((0.2,0.8,0.2,0.8)\).", r"Pattern B: \((0.2,0.8,0.2,0.8)\).", 1, 35),
    (18336, r"\(e^{i\gamma}\psi.[31]\)", r"\(e^{i\gamma}\psi\).[31]", 1, 36),
    (20591, r"\(U_{Q}=Q\varphi.[45]\)", r"\(U_{Q}=Q\varphi\).[45]", 1, 36),
    # row 37: one form for the signed units in each table (text, as in the other cells)
    (18964, r"| \(\Phi^{-}\) | 1 | \(-1\) | 1 |", r"| \(\Phi^{-}\) | 1 | −1 | 1 |", 1, 37),
    (18966, r"| \(\Psi^{-}\) | \(-1\) | \(-1\) | \(-1\) |", r"| \(\Psi^{-}\) | −1 | −1 | −1 |", 1, 37),
    (21534, r"| Triplet \(t_{0}\) | \(-1\) | \(+1\) | \(+A/4\) |", r"| Triplet \(t_{0}\) | −1 | +1 | \(+A/4\) |", 1, 37),
    (19478, r"\(\langle g_{x}'|g_{x}\rangle\)", r"\(\langle g_{x'}|g_{x}\rangle\)", 1, 38),
    (20233, r"\(\{b\}\not\subset\varnothing\)", r"\(\{b\}\not\subseteq\varnothing\)", 1, 39),
    (16784, r"inequalities.[22][23]", r"inequalities.[22,23]", 1, 40),
    (17043, r"optimal control.[25][26]", r"optimal control.[25,26]", 1, 40),
    (22547, r"\(B=Eh_{p}^{3}/[12(1-\nu_{P}^{2})]\), with Young's modulus \(E\) and",
            r"\(B=E_{Y}h_{p}^{3}/[12(1-\nu_{P}^{2})]\), with Young's modulus \(E_{Y}\) and", 1, 41),
    (23307, r"\(y_{\pm} = gX_{\pm+}\delta_\pm\)", r"\(y_{\pm}=gX_{\pm}+\delta_{\pm}\)", 1, 42),
    (26401, r"\(\widehat A_H^{,i}\)", r"\(\widehat A_H^{\,i}\)", 1, 43),
    (26401, r"\(K_H^{,i}\)", r"\(K_H^{\,i}\)", 1, 43),
    # G1 (Revision 19 review): the Hilbert space is H throughout the book
    (34907, r"every two distinct rays span \(\mathcal H\). Hence \(B\vee C=\mathcal H\)", r"every two distinct rays span \(H\). Hence \(B\vee C=H\)", 1, "G1"),
]
