# Revision 20 hand edits, part D: READ_LOG_20 rows 45 to 51.
# (Master 19 final line, old, new, count of old on that line at the time of the edit, row)
# Rows 45 and 50 finish the Revision 9 rule J4: the group's own texts are not cited, named or
# pointed to; what the book takes from them is said as its own (p1125: "The notes cite outside
# sources only").
EDITS = [
    # row 45: six passages in Part X
    (26942, r"The source's practical aim of preventing excess can therefore be examined",
            r"A counterweight's practical aim of preventing excess can therefore be examined", 1, 45),
    (27138, r"The Codex's phrase “Firm in boundary. Soft in heart.” proposes",
            r"The phrase “Firm in boundary. Soft in heart.” proposes", 1, 45),
    (27669, r"The strategic caution, “Goodwill alone cannot make incompatible requirements fit,” is exact within this construction.",
            r"The caution that goodwill alone cannot make incompatible requirements fit is exact within this construction.", 1, 45),
    (27783, r"The Principle of Non-defeat directs attention", r"A principle of non-defeat directs attention", 1, 45),
    (27977, r"The practical sources distinguish releasing hatred from abandoning boundaries or forgetting what occurred.",
            r"Releasing hatred is distinct from abandoning boundaries or forgetting what occurred.", 1, 45),
    (28131, r"The source's spiral of seeing, accepting, and loving offers", r"The spiral of seeing, accepting, and loving offers", 1, 45),
    # row 46: the window example is Mary Parker Follett's; credited in the text and in note [104]
    (26930, r"Consider a window example: opposed demands", r"Consider Mary Parker Follett's window example: opposed demands", 1, 46),
    (27092, r"No claim that every conflict admits a lossless solution is adopted.",
            r"No claim that every conflict admits a lossless solution is adopted. The window example is Mary Parker Follett's: “Constructive Conflict,” a paper presented at a Bureau of Personnel Administration conference, January 1925, in E. M. Fox and L. Urwick, eds., Dynamic Administration: The Collected Papers of Mary Parker Follett (London: Pitman, 1973), 1–20. The window passage was consulted in an excerpt from that edition; no full-paper audit is claimed.", 1, 46),
    (27393, r"differs from a understood limit", r"differs from an understood limit", 1, 47),
    # row 48: the variable a set as plain text (five more places)
    (29227, r"on bits, changing a matters when", r"on bits, changing \(a\) matters when", 1, 48),
    (29236, r"| Rule | Depends on a? |", r"| Rule | Depends on \(a\)? |", 1, 48),
    (29293, r"Recovering a uses \(q(a,b)=a\);", r"Recovering \(a\) uses \(q(a,b)=a\);", 1, 48),
    (29353, r"One accounting rule changes a first", r"One accounting rule changes \(a\) first", 1, 48),
    (29775, r"approaches one as a approaches one.", r"approaches one as \(a\) approaches one.", 1, 48),
    # row 49: Chapter 101 writes the support half-width r, as Chapter 107 does (line 27519)
    (26454, r"with \(\omega_0>0\). Under the declared disturbance class,",
            r"with \(\omega_0>0\). Write the preserved half-width as \(r\) here, distinguishing it from the resource ceiling \(R\) of §101.5. Under the declared disturbance class,", 1, 49),
    (26459, r"R=b-\frac{D}{\omega_0}>0.", r"r=b-\frac{D}{\omega_0}>0.", 1, 49),
    (26462, r"\(p=(b/R)\xi\) preserves \(K=[-R,R]\).", r"\(p=(b/r)\xi\) preserves \(K=[-r,r]\).", 1, 49),
    (26464, r"At \(\xi=R\), demanding", r"At \(\xi=r\), demanding", 1, 49),
    (26467, r"\omega_0(R-p)+D\le0", r"\omega_0(r-p)+D\le0", 1, 49),
    (26482, r"|\hat\xi|+w(\tau)\le R.", r"|\hat\xi|+w(\tau)\le r.", 1, 49),
    (26487, r"Then \(R=0.8\ \mathrm{m}\).", r"Then \(r=0.8\ \mathrm{m}\).", 1, 49),
    (32610, r"| \(R\) | Relation; line reversal; resource bound; with a subscript, the reciprocal map \(R_K\) |",
            r"| \(R\) | Relation; line reversal; resource bound; support half-width (\(r\) in Chapters 101 and 107); with a subscript, the reciprocal map \(R_K\) |", 1, 49),
    # row 50: seven places that still point to the group's own texts
    (14401, r"including the project's neural-field and holographic proposals", r"including neural-field and holographic proposals", 1, 50),
    (30335, r" Selected passages in the project's Method source inform the treatment of situated judgment, a repertoire that need not be compulsorily activated, and provisional completion.", r"", 1, 50),
    (30487, r" Selected passages in the project's Method source inform the revisability of an initial question and the need to distinguish earlier conjecture from claims grounded in a subsequently read source.", r"", 1, 50),
    (31412, r" Selected Pattern passages inform the demand to identify objects, transformations, and preserved compositions.", r"", 1, 50),
    (31923, r"[130] The shared-seed and branch-comparison protocol develops the project's recorded distinction between common input, separate composition, and constructive comparison. Selected Method and Pattern passages inform reciprocal challenge, exchange of functions, and continuity at a handoff.",
            r"[130] The shared-seed and branch-comparison protocol distinguishes common input, separate composition, and constructive comparison.", 1, 50),
    (31226, r"[126] EX19 is the constructed passage and complete membership specification in the documented construction, used in Chapter 31 and later representation cases.",
            r"[126] EX19 is the constructed passage and complete membership specification of Chapter 31, used there and in later representation cases.", 1, 50),
    (32060, r" The retained correction record documents the stronger combined-adjustment restatement and its correction; this chapter reuses an already identified repair.",
            r" This chapter reuses an already identified repair.", 1, 50),
    # row 51: the starred minimizers written with a subscript star, as elsewhere
    (33624, r"and \(q^{*}=\mu/g\), the exact", r"and \(q_{*}=\mu/g\), the exact", 1, 51),
    (32878, r"The candidate \(f^{*}(t)=t\) has cost one.", r"The candidate \(f_{*}(t)=t\) has cost one.", 1, 51),
    (32888, r"Thus \(f^{*}=t\) is the unique global minimizer", r"Thus \(f_{*}=t\) is the unique global minimizer", 1, 51),
]

# Review fixes (independent review of the Revision 20 package, 2026-11-20)
EDITS += [
    # row 44: B.6 no longer says "also written ln"; the book writes log for the natural logarithm
    (32572, r"Shannon entropy uses \(\log_{2}\) when measured in bits; the logarithmic coordinates of Chapter 27 use the natural logarithm, also written ln.",
            r"Shannon entropy uses \(\log_{2}\) when measured in bits; elsewhere \(\log\) is the natural logarithm, as in the logarithmic coordinates of Chapters 18 and 27.", 1, 44),
    # row 44: Chapter 43 measures entropy in bits; its proof uses the natural logarithm, said so
    (13444, r"Expanding the entropy expressions gives", r"Expanding the entropy expressions with the natural logarithm gives", 1, 44),
]
