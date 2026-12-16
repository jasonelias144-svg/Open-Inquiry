# Proof audit: *A Mathematical Theory of Opposites*

Edit loop stage 7 ([method](../../process/edit-loop.md#7-proof-review)),
done by Claude on Master 16 on 2026-11-19.

## Outcome

- **159 labelled results; no errors found.** Every proof was read in full.
- **157 are proved in Lean:** 150 fully, and 7 in part, where the register
  says which part the machine checked and which part was read.
- **2 are checked by reading only:** one is a cost statement about an
  algorithm and one a consequence of the divergence theorem with modelling
  remarks; the note on each row says why.
- **4 notes**, none of which needs a change to the text:
  1. Result 72.6.1 uses a fact the text leaves implicit: for two unit vectors
     and any outcome projector, the outcome probabilities differ by at most
     the distance between the vectors. Lean proves it (`prob_diff_le`). An
     optional half-sentence could state it.
  2. Result 69.8.1: the guard cell cannot be reached because the input is
     nonempty (n ≥ 1). The book's input convention (Section 69.3) already
     says so.
  3. Results 56.7.2, 58.5.1 and 58.7.1: the book's histories are piecewise
     continuous; the Lean versions take them right-continuous and use the
     right derivative, which gives the same solution.
  4. The table in Section 64.10 holds for 0 < α ≤ 1 (at α = 0 that cut is
     every tone); the book uses α = 0.3, 0.5 and 0.7.

## The Lean library

- Lean 4 `v4.36.0` with Mathlib at the matching tag (`v4.36.0`, commit
  `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`); 42 files in the library `AMTO`.
- `lake build AMTO` builds it with no errors.
- A check program (`check/AllAxioms.lean`) collects the axioms behind every
  declaration: 690 declarations checked, none using an axiom beyond Lean's
  standard three (`propext`, `Classical.choice`, `Quot.sound`). No `sorry`.
- The [Lean companion](../../../opposites/lean/README.md) includes later updates.

## How to read the register

- **Status:** `Lean` (proved by machine), `computation`, `reading` (read in
  full and judged correct), `problem` (none here). A combined status such as
  "Lean (core); reading (gate bookkeeping)" names exactly which part each
  method covers.
- **Evidence:** the Lean file and the theorem names, in the companion library.
- **Line in Master 16:** where the label stands in Master 16
  (SHA-256 `7ec9d6229daeac364e58dbd8f785496a57f060064b259cede76337e037c29ec7`).
- The register's column of the book's own words (the first words of each
  proof) is left out here, as this is a tabular summary.

## The register

| Result | Section | Line in Master 16 | Status | Evidence | Note |
|---|---|---:|---|---|---|
| Result 3.6.1 (G03) | 3.6 | 1251 | Lean | `AMTO/Part1.lean: result_3_6_1` | book proof read: correct |
| Result 10.3.1 | 10.3 | 4122 | Lean | `AMTO/Part1.lean: result_10_3_1` | book proof read: correct |
| Result 12.2.1 | 12.2 | 5094 | Lean | `AMTO/Part1.lean: result_12_2_1` | book proof read: correct |
| Result 12.3.1 (G01) | 12.3 | 5137 | Lean | `AMTO/Part1.lean: result_12_3_1` | book proof read: correct |
| Result 12.4.1 | 12.4 | 5187 | Lean | `AMTO/Part1.lean: result_12_4_1, result_12_4_1_attained` | book proof read: correct |
| Result 12.5.1 | 12.5 | 5250 | Lean | `AMTO/Part1.lean: result_12_5_1` | book proof read: correct |
| Result 12.6.3 (G05) | 12.6 | 5317 | Lean | `AMTO/Part1.lean: result_12_6_3_count, result_12_6_3_realized` | book proof read: correct |
| Result 12.8.1 (G16) | 12.8 | 5452 | Lean | `AMTO/Part1.lean: result_12_8_1` | book proof read: correct |
| Result 13.8.1 | 13.8 | 6077 | Lean | `AMTO/Part1.lean: result_13_8_1` | book proof read: correct |
| Result 13.8.2 | 13.8 | 6102 | Lean | `AMTO/Part1.lean: result_13_8_2` | book proof read: correct |
| Result 13.9.1 | 13.9 | 6130 | Lean | `AMTO/Part1.lean: result_13_9_1` | book proof read: correct |
| Result 14.2.1 | 14.2 | 6308 | Lean | `AMTO/Ch14.lean: result_14_2_1, result_14_2_1_one_case` | book proof read: correct |
| Result 14.3.1 | 14.3 | 6356 | Lean | `AMTO/Ch14.lean: result_14_3_1` | book proof read: correct |
| Result 14.5.1 | 14.5 | 6423 | Lean | `AMTO/Ch14.lean: result_14_5_1, exclusion_iff_no_11, coverage_iff_no_00` | book proof read: correct |
| Result 14.6.1 (G02) | 14.6 | 6453 | Lean | `AMTO/Ch14.lean: result_14_6_1` | book proof read: correct |
| Result 15.4.2 | 15.4 | 6798 | Lean | `AMTO/Ch15_17.lean: result_15_4_2` | book proof read: correct |
| Result 15.6.1 (G06) | 15.6 | 6873 | Lean | `AMTO/Ch15_17.lean: result_15_6_1` | book proof read: correct |
| Result 15.8.1 (G07) | 15.8 | 6951 | Lean | `AMTO/Ch15_17.lean: result_15_8_1` | book proof read: correct |
| Result 17.4.1 (G17) | 17.4 | 7472 | Lean | `AMTO/Ch15_17.lean: result_17_4_1` | book proof read: correct |
| Result 18.5.2 | 18.5 | 7809 | Lean | `AMTO/Ch18.lean: result_18_5_2, result_18_5_2_example` | book proof read: correct |
| Result 18.7.1 | 18.7 | 7887 | Lean | `AMTO/Ch18.lean: result_18_7_1` | book proof read: correct (coordinate change x' = αx + β from 18.7) |
| Result 20.5.3 (G08) | 20.5 | 8363 | Lean | `AMTO/Ch20.lean: result_20_5_3` | book proof read: correct (h surjective, as the section assumes) |
| Result 20.5.4 | 20.5 | 8387 | Lean | `AMTO/Ch20.lean: result_20_5_4, result_20_5_4_example` | book proof read: correct |
| Result 20.6.1 | 20.6 | 8416 | Lean | `AMTO/Ch20.lean: result_20_6_1` | book proof read: correct |
| Result 20.7.1 | 20.7 | 8435 | Lean | `AMTO/Ch20c.lean: result_20_7_1 (with ratio_split)` | book proof read: correct; Lean proves all four parts |
| Result 20.7.2 | 20.7 | 8462 | Lean | `AMTO/Ch20b.lean: result_20_7_2, result_20_7_2_identity` | book proof read: correct |
| Result 20.7.3 | 20.7 | 8475 | Lean | `AMTO/Ch20b.lean: result_20_7_3` | book proof read: correct |
| Result 21.4.2 | 21.4 | 8619 | Lean | `AMTO/Ch21.lean: result_21_4_2` | book proof read: correct |
| Result 21.4.3 | 21.4 | 8634 | Lean | `AMTO/Ch21.lean: result_21_4_3` | book proof read: correct |
| Result 21.5.2 | 21.5 | 8662 | Lean | `AMTO/Ch21.lean: result_21_5_2, result_21_5_example` | book proof read: correct |
| Result 22.2.2 | 22.2 | 8812 | Lean | `AMTO/Ch22.lean: result_22_2_2, result_22_2_2_remark` | book proof read: correct |
| Result 22.3.1 | 22.3 | 8829 | Lean | `AMTO/Ch22.lean: result_22_3_1, result_22_3_1_order` | book proof read: correct |
| Result 22.5.3 | 22.5 | 8908 | Lean | `AMTO/Ch22.lean: result_22_5_3, result_22_5_example` | book proof read: correct (partial maps as Option-valued maps) |
| Result 23.1.2 | 23.1 | 9075 | Lean | `AMTO/Ch23a.lean: result_23_1_2` | book proof read: correct |
| Result 23.2.1 | 23.2 | 9106 | Lean | `AMTO/Ch23a.lean: result_23_2_1_blocks, result_23_2_1_partition` | book proof read: correct; Lean proves both directions |
| Result 23.3.1 | 23.3 | 9111 | Lean | `AMTO/Ch23a.lean: result_23_3_1` | book proof read: correct |
| Result 23.3.2 | 23.3 | 9128 | Lean | `AMTO/Ch23a.lean: result_23_3_2 (via Mathlib's count of permutations by cycle type)` | book counting argument read: correct |
| Result 23.4.1 (G04) | 23.4 | 9159 | Lean | `AMTO/Ch23b.lean: result_23_4_1` | book proof read: correct |
| Result 23.6.1 | 23.6 | 9194 | Lean | `AMTO/Ch23b.lean: result_23_6_1, result_23_6_1_example` | book proof read: correct |
| Result 23.8.2 (G12) | 23.8 | 9252 | Lean | `AMTO/Ch23b.lean: result_23_8_2` | book proof read: correct |
| Result 23.9.1 | 23.9 | 9276 | Lean | `AMTO/Ch23b.lean: result_23_9_1, result_23_9_1_words` | book proof read: correct; the 8 fixed words of line reversal checked |
| Result 25.3.2 | 25.3 | 9595 | Lean | `AMTO/Ch25a.lean: result_25_3_2` | book proof read: correct |
| Result 25.5.2 | 25.5 | 9648 | Lean | `AMTO/Ch25a.lean: result_25_5_2` | book proof read: correct |
| Result 25.5.4 | 25.5 | 9658 | Lean | `AMTO/Ch25a.lean: result_25_5_4` | book proof read: correct |
| Result 25.6.1 | 25.6 | 9673 | Lean | `AMTO/Ch25a.lean: result_25_6_1, result_25_6_1_period` | book proof read: correct |
| Result 25.8.1 (G13) | 25.8 | 9738 | Lean | `AMTO/Ch25b.lean: result_25_8_1` | book claim checked over all 64 words |
| Result 25.9.1 | 25.9 | 9765 | Lean | `AMTO/Ch25b.lean: result_25_9_1 (Mathlib's Burnside lemma)` | book argument read: correct |
| Result 26.8.1 | 26.8 | 10005 | Lean (table); reading (general rule) | `AMTO/Ch25b.lean: result_26_8_1_table, result_26_8_1_orbits` | every entry of the table, the totals and the 8 orbits checked over all 64 words; the general rule 2^c(p) read correct, not formalised for arbitrary p |
| Result 27.3.2 | 27.3 | 10161 | Lean | `AMTO/Ch27.lean: result_27_3_2` | book proof read: correct |
| Result 27.4.1 | 27.4 | 10188 | Lean | `AMTO/Ch27.lean: result_27_4_1_lin, result_27_4_1_log, result_27_4_1_example` | book proof read: correct |
| Result 27.5.1 | 27.5 | 10215 | Lean | `AMTO/Ch27.lean: result_27_5_1, result_27_5_1_partner` | book proof read: correct |
| Result 27.7.1 | 27.7 | 10269 | Lean | `AMTO/Ch27.lean: result_27_7_1` | book proof read: correct |
| Result 28.2.2 | 28.2 | 10402 | Lean | `AMTO/Ch28.lean: result_28_2_2, result_28_2_2_affine` | book proof read: correct |
| Result 28.3.2 | 28.3 | 10430 | Lean | `AMTO/Ch28.lean: result_28_3_2` | book proof read: correct |
| Result 28.3.3 | 28.3 | 10433 | Lean | `AMTO/Ch28.lean: result_28_3_3` | book proof read: correct |
| Result 28.3.4 | 28.3 | 10436 | Lean | `AMTO/Ch28.lean: result_28_3_4` | book proof read: correct |
| Result 28.3.5 | 28.3 | 10445 | Lean | `AMTO/Ch28.lean: result_28_3_5` | book proof read: correct |
| Result 28.6.1 | 28.6 | 10513 | Lean | `AMTO/Ch28.lean: result_28_6_1, result_28_6_1_example` | book proof read: correct |
| Result 28.9.2 | 28.9 | 10571 | Lean | `AMTO/Ch28.lean: result_28_9_2, result_28_9_2_example` | book proof read: correct |
| Result 29.2.2 | 29.2 | 10687 | Lean | `AMTO/Ch29.lean: result_29_2_2, result_29_2_2_examples` | book proof read: correct |
| Result 29.3.2 (G10) | 29.3 | 10711 | Lean | `AMTO/Ch29.lean: result_29_3_2` | book proof read: correct |
| Result 29.3.3 | 29.3 | 10714 | Lean | `AMTO/Ch29.lean: result_29_3_3` | book proof read: correct |
| Result 29.5.1 | 29.5 | 10739 | Lean | `AMTO/Ch29.lean: result_29_5_1` | book proof read: correct |
| Result 30.6.1 | 30.6 | 10952 | Lean | `AMTO/Ch30_34.lean: result_30_6_1` | book proof read: correct |
| Result 32.3.1 | 32.3 | 11193 | Lean | `AMTO/Ch30_34.lean: result_32_3_1` | book proof read: correct |
| Result 34.4.2 | 34.4 | 11599 | Lean | `AMTO/Ch30_34.lean: result_34_4_2` | book proof read: correct |
| Result 34.4.3 | 34.4 | 11602 | Lean | `AMTO/Ch30_34.lean: result_34_4_3, result_34_5_1_examples` | book proof read: correct |
| Result 34.5.1 | 34.5 | 11609 | Lean | `AMTO/Ch30_34.lean: result_34_5_1, result_34_5_1_examples` | book proof read: correct |
| Result 35.5.1 (G20) | 35.5 | 11823 | Lean | `AMTO/Ch35_38.lean: result_35_5_1, result_35_5_1_values` | book proof read: correct; table values of 35.4 checked |
| Result 37.3.1 (G11) | 37.3 | 12255 | Lean | `AMTO/Ch35_38.lean: result_37_3_1` | book proof read: correct; every row of the table checked |
| Result 38.9.2 | 38.9 | 12588 | Lean | `AMTO/Ch35_38.lean: result_38_9_2, result_38_9_2_example` | book proof read: correct |
| Result 41.2.1 | 41.2 | 13004 | Lean | `AMTO/Ch41_42.lean: result_41_2_1` | book proof read: correct |
| Result 41.4.1 | 41.4 | 13045 | Lean | `AMTO/Ch41_42.lean: result_41_4_1, result_41_4_1_example` | book proof read: correct |
| Result 41.4.2 | 41.4 | 13052 | Lean | `AMTO/Ch41_42.lean: result_41_4_2` | book proof read: correct |
| Result 41.10.1 | 41.10 | 13148 | Lean | `AMTO/Ch41_42.lean: result_41_10_1` | book proof read: correct |
| Result 42.7.1 | 42.7 | 13305 | Lean | `AMTO/Ch41_42.lean: result_42_7_1, result_42_7_1_example` | book proof read: correct |
| Result 43.4.2 | 43.4 | 13433 | Lean | `AMTO/Ch43.lean: result_43_4_2` | book proof read: correct (natural logarithms in Lean; bits differ by ln 2) |
| Result 43.4.4 | 43.4 | 13444 | Lean | `AMTO/Ch43.lean: result_43_4_4` | book proof read: correct; Lean proves symmetry, nonnegativity and the equality case |
| Result 43.5.1 | 43.5 | 13461 | Lean | `AMTO/Ch43.lean: result_43_5_1` example numbers by computation | book proof read: correct; example H(X)=0.4690, H(X\|Y)=0.2000, I=0.2690, H(X\|Y=1)=1 bit checked |
| Result 44.2.3 | 44.2 | 13625 | Lean | `AMTO/Ch44_45.lean: result_44_2_3` | book proof read: correct |
| Result 44.4.1 | 44.4 | 13655 | Lean | `AMTO/Ch44_45.lean: result_44_4_1, result_44_4_1_sign` | book proof read: correct |
| Result 45.2.1 (G08) | 45.2 | 13809 | Lean | `AMTO/Ch44_45.lean: result_45_2_1` | book proof read: correct |
| Result 45.5.1 | 45.5 | 13863 | Lean | `AMTO/Ch44_45.lean: result_45_5_1` | book proof read: correct |
| Result 45.9.2 | 45.9 | 13966 | Lean | `AMTO/Ch44_45.lean: result_45_9_2` | book proof read: correct |
| Result 45.9.3 (G09) | 45.9 | 13969 | Lean | `AMTO/Ch45_49.lean: result_45_9_3` | book proof read: correct |
| Result 45.11.1 | 45.11 | 13993 | Lean | `AMTO/Ch45_49.lean: result_45_11_1` | book proof read: correct |
| Result 46.4.1 | 46.4 | 14079 | Lean | `AMTO/Ch45_49.lean: result_46_4_1, result_46_4_1_count, result_46_4_1_example` | book proof read: correct |
| Result 48.2.1 | 48.2 | 14460 | Lean | `AMTO/Ch45_49.lean: result_48_2_1` | book proof read: correct |
| Result 49.4.1 | 49.4 | 14668 | Lean | `AMTO/Ch45_49.lean: result_49_4_1, result_49_4_1_boundary` | book proof read: correct |
| Result 51.3.1 (G18) | 51.3 | 15075 | Lean | `AMTO/Ch51.lean: result_51_3_1` | Both claims: decay for every start iff 0\<k\<2; bounded for every start iff 0\<=k\<=2. |
| Result 51.8.1 | 51.8 | 15158 | Lean | `AMTO/Ch51.lean: result_51_8_1, result_51_8_1_step` | Full iff proved: energy function for 0\<k\<1; eigen-history for k\<=0; invariant a^2-ab+kb^2 scaled by k for k>=1. Root-location sentences checked by reading. |
| Result 53.12.1 | 53.12 | 15640 | Lean | `AMTO/Ch53_54.lean: result_53_12_1` | Full-state period exists iff omega1/omega2 rational (both directions). |
| Result 54.4.1 | 54.4 | 15731 | Lean | `AMTO/Ch53_54.lean: result_54_4_1_fixed, _rates, _time, _global, section_54_5_numbers` AMTO/PhaseLine.lean | All claims: the two fixed phases and their distinctness mod 2pi; slope signs; kappa = sqrt(4K^2-delta^2) > 0; 1/kappa unbounded as \|delta\| -> 2K; every solution not starting at Delta_u mod 2pi converges to Delta_s mod 2pi (barrier and phase-line lemmas). 54.5 decimals 0.6435, 36.87 deg, 2.4981 by computation. |
| Result 55.2.1 | 55.2 | 15940 | Lean | `AMTO/Ch55.lean: result_55_2_1_rm_eq_one, _shift, _perm, _reflect, _directions, _antipodal` | All claims: r_m = 1 iff all exp(i m theta_j) coincide (m=1 in-phase); shift, permutation, reflection invariances; directions are multiples of 2pi/m from a reference, any populations; antipodal pair has r1=0, r2=1. |
| Result 55.7.1 | 55.7 | 16032 | Lean | `AMTO/Ch55.lean: result_55_7_1, result_55_7_1_examples` | Antiphase targets satisfiable iff bipartite (2-colourable); proof differs from the book (floor parity of theta/pi) but proves the same claim. Four-cycle satisfiable, complete graph on four nodes not. |
| Result 55.11.1 | 55.11 | 16098 | Lean | `AMTO/Ch55.lean: result_55_11_1_gradient, _hessian, _centered, _estimate, _stable, _reversed` | All claims: zero gradient; Hessian form (1/2)sum(eta_i-eta_j)^2; centered H = 3/2 I (rate -3a/2); explicit local estimate c=3/4 when pair differences \<= 1/2; centered start with \|eta\|^2\<1/8 stays and decays like exp(-(3a/2)t); reversed law: only the shape itself stays near. Common-rotation sentence by reading (trivial). |
| Result 56.7.2 | 56.7 | 16252 | Lean | `AMTO/Ch56_58.lean: result_56_7_2_necessity, _necessity_xi, _sufficiency` ge_of_rderiv_linear | Capture iff \|x0+v0/omega0\| \<= b, for piecewise-continuous (right-continuous) pressure histories. Necessity proved by a comparison bound xi(t) >= b+(xi0-b)e^{omega0 t} rather than the integrating-factor average; same claim. |
| Result 57.5.2 | 57.5 | 16468 | Lean | `AMTO/Ch56_58.lean: result_57_5_2_V, _antitone, _kernel, _A, _example` | All claims: V_n = starts with n admitted updates in K; decreasing; stabilize on a finite carrier; stable set = viability kernel; A_n = reach G within n updates in K; the 0->2->1->1 example (A_n = V_n = Viab = {1}). |
| Result 57.11.1 | 57.11 | 16558 | Lean | `AMTO/Ch56_58.lean: result_57_11_1` | Adding controls enlarges V_n, Viab and A_n. The sentences on universal properties, larger disturbance classes and model changes checked by reading (immediate). |
| Result 57.12.1 | 57.12 | 16567 | Lean | `AMTO/Ch56_58.lean: result_57_12_1, result_57_12_1_example, result_56_7_2_sufficiency` | Certificate logic; EX09: xi=3b/4 outside \|xi\|\<=b/2 yet capturable. Last two sentences (physical applicability) are not mathematical claims. |
| Result 58.5.1 (G19) | 58.5 | 16666 | Lean | `AMTO/Ch56_58.lean: result_58_5_1, result_58_5_1_margins` le_of_rderiv_barrier | K=[-R,R] preserved by the clipped feedback for every disturbance \|d\|\<=D (barrier argument on the actual clipped equation, so no appeal to uniqueness needed); margins h(t) >= e^{-gamma t} h(0). |
| Result 58.7.1 | 58.7 | 16703 | Lean | `AMTO/Ch56_58.lean: result_58_7_1` | Outside K: xi(t) >= R+(xi0-R)e^{omega0 t} for every pressure history with p \<= b under d=D, unbounded; mirror case by symmetry. With 58.5.1, K is exact. |
| Result 59.8.1 | 59.8 | 16936 | Lean | `AMTO/Ch59_60.lean: result_59_8_1` | Age of the latest applied sample lies in [L, L+Ts), every value attained. Burst and hold-duration sentences checked by reading (no formal claim beyond the definitions). |
| Result 60.9.1 | 60.9 | 17157 | Lean | `AMTO/Ch59_60.lean: result_60_9_1_feasible, _constant, _min, _time` | Feasibility L \<= UT and constant input; integral identity and minimum L^2/T; minimum arrival time L/U. Terminal condition stated as the integral of u (z(T) = integral of u). |
| Result 62.1.2 | 62.1 | 17401 | Lean | `AMTO/Ch62_64.lean: result_62_1_2_injective, _range, _leading_zero` | Fixed width: equal value iff equal words; values are exactly 0..2^n-1; U3(011)=U2(11)=3. |
| Result 62.4.1 | 62.4 | 17451 | Lean | `AMTO/Ch62_64.lean: result_62_4_1, column` | Ripple-carry correctness U(a)+U(b)+c0 = U(s)+2^n c_n, by the column identity and induction. |
| Result 62.6.1 | 62.6 | 17489 | Lean | `AMTO/Ch62_64.lean: result_62_6_1_mod, result_62_6_1_examples` | Modulo 2^n; the three worked examples (111+001; 0111+0001 signed -8; 1111+0001) by decide. |
| Result 63.3.1 | 63.3 | 17638 | Lean | `AMTO/Ch62_64.lean: result_63_3_1` | All listed laws (De Morgan, commutative, associative, identities, idempotence, distributive, absorption, XOR) by decide. |
| Result 63.5.1 | 63.5 | 17683 | Lean | `AMTO/Ch62_64.lean: result_63_5_1` | Complement, intersection, union, symmetric difference as NOT, AND, OR, XOR. |
| Result 63.5.2 | 63.5 | 17686 | Lean | `AMTO/Ch62_64.lean: result_63_5_2, result_63_5_2_unique` | Bijection Set X ~ (X -> Bool) for any X; uniqueness of the subset. |
| Result 64.8.1 | 64.8 | 17936 | Lean | `AMTO/Ch62_64.lean: result_64_8_1, result_64_8_1_square` | Reconstruction mu(x) = sup({0} u {alpha in (0,1] : x in F_alpha}); squaring keeps order, cut becomes sqrt-alpha cut. |
| Result 64.10.1 | 64.10 | 17991 | Lean | `AMTO/Ch62_64.lean: result_64_10_1, _negation, section_64_10_cuts` | Cuts of min/max are intersection/union; negation not preserved (alpha=1/2); the ramp table cuts [0.25+0.5a,1] and [0,0.75-0.5a]. |
| Result 65.9.2 | 65.9 | 18231 | Lean | `AMTO/Ch65_68.lean: result_65_9_2, result_65_9_2_numbers` | Lukasiewicz transitivity on [0,1] with equality when b is between; numbers 0.7, 0.7, 0.4, min 0.7, product 0.49; crisp cut at 0.7 not transitive. |
| Result 66.5.2 | 66.5 | 18379 | Lean | `AMTO/Ch65_68.lean: result_66_5_2_projection, _cauchy_schwarz, _probability, _update, _line, _example` | P^2=P, P self-adjoint, Pythagoras; Cauchy-Schwarz; p = \<psi,P psi> = \|P psi\|^2 in [0,1], complement 1-p, zero subspace 0, whole space 1; normalized update; one-dimensional case; C^3 example (1 vs 1/2). Sum over a general complete orthogonal family of more than two outcomes checked by reading (two-outcome case in Lean). |
| Result 67.4.1 | 67.4 | 18616 | Lean | `AMTO/Ch65_68.lean: result_67_4_1` | B v C = H, A ^ (B v C) = A, A ^ B = A ^ C = 0, so distributivity fails. |
| Result 67.5.1 | 67.5 | 18659 | Lean | `AMTO/Ch65_68.lean: result_67_5_1` | Orthomodular law E \<= F => F = E v (E^perp ^ F), via Mathlib sup_orthogonal_inf_of_hasOrthogonalProjection. |
| Result 68.1.1 | 68.1 | 18814 | Lean | `AMTO/Ch65_68.lean: result_68_1_1, _normalize, _example` | Product iff ad-bc=0; factors can be normalized; (\|00>+\|10>)/sqrt2 = \|+> (x) \|0>. Partition remark is interpretive. |
| Result 68.3.2 | 68.3 | 18869 | Lean | `AMTO/Ch65_68.lean: result_68_3_2` | rho_A = C C^H and rho_B have rank(C); C C^H and C^H C share nonzero eigenvalues (charpoly identity); product iff rank one. Existence of the Schmidt form (SVD, orthonormal local families) checked by reading; Mathlib has no SVD. |
| Result 68.9.1 | 68.9 | 19010 | Lean | `AMTO/Ch68b_70.lean: result_68_9_1` | tr[rho_prime (I (x) F)] = tr[rho (I (x) F)] for Kraus operators with sum K^H K = I, any finite dimensions. |
| Result 68.13.1 | 68.13 | 19111 | Lean | `AMTO/Ch68c.lean: rho_pauli, halves, six_products, below_third, separable_below_third, ptB_kronecker, separable_ptB_posSemidef, ptB_eigen, entangled_above_third, correlation, chsh_bound, chsh_attained` | Separable exactly for v \<= 1/3 (explicit decomposition into the six product preparations and I/4) and entangled for v > 1/3 (partial transpose: eigenvalues (1-3v)/4 once, (1+v)/4 three times; separable states have positive partial transpose, mixed local states allowed). Correlation -v a.b derived from the state; \|S\| \<= v(\|b0+b1\|+\|b0-b1\|) \<= 2 sqrt2 v, attained; CHSH violation iff v > 1/sqrt2. Interpretive remarks (no converse, constant-output observables) by reading. |
| Result 69.5.1 | 69.5 | 19251 | Lean | `AMTO/Ch69.lean: seek_phase, boundary, carry_phase, result_69_5_1_no_overflow, _overflow, _time` | Machine defined from the six rules; for every n and every input: Seek phase, boundary step, carry invariant by induction, halting at exactly n+k+2 (never before, fixed after), output value U+1 in both cases (overflow block read from cell -1), head positions in [0,n] or [-1,n]. |
| Result 69.8.1 | 69.8 | 19329 | Lean (core); reading (gate bookkeeping) | `AMTO/Ch69b.lean: head_bound, far_cells, locality, window` | Any machine with moves -1/0/1: head within [-T,T] after T steps; unreached cells unchanged; next label of a cell = fixed function loc of the three labels (halted configurations padded); window [-T-1,n+T] with untouched guard cells for n >= 1; (n+2T+2)T \<= 5(max(n,T)+1)^2. Not formalized: that a finite truth table is a constant-size Boolean circuit and the resulting gate and depth counts (standard bookkeeping), checked by reading. |
| Result 69.10.2 | 69.10 | 19377 | Lean | `AMTO/Ch68b_70.lean: result_69_10_2` | If n -> C_n (constant circuits outputting [n in A]) were computable, A would be decidable; undecidable predicates exist (Mathlib halting problem). Circuits modelled by their output bit. |
| Result 70.5.1 | 70.5 | 19501 | Lean | `AMTO/Ch68b_70.lean: result_70_5_1_superposition, _reversible, _inverse, _involutions` | U_f maps sum a_x\|x>\|0> to sum a_x\|x>\|f(x)> and is reversible; inverse of a product reverses the order; two involutions compose to a non-involution. Sentences on readout and advantage are interpretive. |
| Result 70.11.1 | 70.11 | 19640 | Lean | `AMTO/Ch68b_70.lean: result_70_11_1, _output, _readout` | Telescoping bound \|U_L..U_1 - V_L..V_1\| \<= sum eps_j for norm \<= 1 gates; output distance; total variation \<= vector distance for normalized amplitudes. |
| Result 71.2.2 | 71.2 | 19711 | Lean | `AMTO/Ch71_73.lean: result_71_2_2_kickback, result_71_2_2_oracle` | Kickback (-1)^f(x) on every branch with target \|->; O_w = I - 2\|w>\<w\| Hermitian, O^2 = I, unitary. Access-cost sentences interpretive. |
| Result 71.5.2 | 71.5 | 19806 | Lean | `AMTO/Ch71_73.lean: grover_iterates, grover_four, result_71_5_2` | k within 1/2 of pi/(4 theta)-1/2 gives success >= 1-1/N and k \<= (pi/4) sqrt N + 1/2; rotation formula G^k\|s> by induction; N=4 values 1/4, 1, 1/4. |
| Result 72.6.1 | 72.6 | 20051 | Lean | `AMTO/Ch72.lean: result_72_6_1_deterministic, result_72_6_1_classical, hybrid, sum_addresses, prob_diff_le, result_72_6_1_quantum` | Classical: any adaptive deterministic strategy succeeds on \<= T+1 marks; mixtures with success >= 2/3 need T >= 2N/3-1. Quantum: hybrid telescoping, sum_w \|Pi_w phi\| \<= sqrt N, \|p_a - p_b\| \<= \|a-b\| for unit vectors, hence T >= (sqrt N/2)(2/3-1/N); oracle modelled by its isometry and \|O_w x - x\| = 2\|Pi_w x\|. Upper-bound and Theta remarks follow from 71.5.2. |
| Result 72.8.1 | 72.8 | 20092 | reading | read in full (see note) | Operation count of one simulation method (O(T 2^q) arithmetic, O(2^q) storage) and the remark that it is not a lower bound: correct; a cost statement about an algorithm, not formalized. |
| Result 73.3.1 | 73.3 | 20244 | Lean | `AMTO/Ch71_73.lean: result_73_3_1` | min/max/1- correspondences, bijection with binary functions, inclusion preserved and reflected, XOR as \|Phi A - Phi B\|, 1+1 outside the cube. |
| Result 73.4.2 | 73.4 | 20279 | Lean | `AMTO/Ch71_73.lean: result_73_4_2_no_negation, result_73_4_2_cuts` `AMTO/Ch62_64.lean: result_64_8_1` | Cuts preserve meet/join; mu=1/2 counterexample; no negation-preserving map into a nontrivial Boolean algebra; same 0.5-cut for 0.6 and 0.9; reconstruction from all cuts (64.8.1). |
| Result 73.5.1 | 73.5 | 20295 | Lean | `AMTO/Ch71_73.lean: mem_Jsub, result_73_5_1` | Coordinate subspaces: meet, join, orthocomplement, inclusion iff, empty set to 0, X to H. |
| Result 73.6.1 | 73.6 | 20331 | Lean | `AMTO/Ch71_73.lean: result_73_6_1` | No injective meet- and join-preserving map of the qubit subspace lattice into a Boolean algebra (uses 67.4.1). |
| Result 75.5.1 | 75.5 | 20725 | Lean (static); reading (release dynamics) | `AMTO/Ch75_77.lean: Kc_injective, opposite_no_zero, like_zero_iff, like_axis, like_axis_outward` | Kernel injective; opposite pair has no zero outside sources; like pair zero exactly at the midpoint; axis field 2y/(a^2+y^2)^{3/2} e_y, outward for y > 0. The sentence that a probe released from rest leaves any small neighbourhood (an ODE consequence of the outward force on the invariant axis) checked by reading. |
| Result 76.2.2 | 76.2 | 20868 | Lean | `AMTO/Ch75_77.lean: result_76_2_2_cancel, result_76_2_2_constant` | Pair forces with F_ij = -F_ji cancel in the total (real vector space); zero derivative gives constant P. Radiation remark interpretive. |
| Result 76.5.2 | 76.5 | 20928 | Lean | `AMTO/Ch75_77.lean: result_76_5_2` | Central equal-and-opposite pair forces give zero total internal moment. |
| Result 76.6.1 | 76.6 | 20956 | Lean | `AMTO/Ch75_77.lean: result_76_6_1` | Origin shift tau_new = tau_old - b x F_net; couple: zero resultant, moment (p-q) x F independent of origin, zero on a common line of action. |
| Result 77.3.1 | 77.3 | 21155 | Lean (specialization); reading (variational equivalence) | `AMTO/Ch75_77.lean: result_77_3_1` | For L = (1/2) m v^2 - U(q): dL/dv = m v, dL/dq = -U(q), so Euler-Lagrange reads m q_ddot = -U prime. The general equivalence of stationary action and the Euler-Lagrange equations (fundamental lemma of the calculus of variations) checked by reading; not in Mathlib in usable form. |
| Result 77.7.3 | 77.7 | 21247 | Lean | `AMTO/Ch75_77.lean: result_77_7_3, result_77_7_3_energy` | dE_L/dt = -dL/dt(partial) along Euler-Lagrange solutions, given the chain rule for L along the path; E_L = K + U for L = (1/2)mv^2 - U. |
| Result 77.8.1 | 77.8 | 21256 | Lean | `AMTO/Ch75_77.lean: result_77_8_1, result_77_8_1_constant` | S prime = S + f(end) - f(start) by the fundamental theorem of calculus, same for all paths with fixed endpoints; constant C in U lowers S by C(t1-t0). |
| Result 78.2.2 | 78.2 | 21382 | Lean | `AMTO/Ch78_80.lean: result_78_2_2, result_78_2_2_length` | Kinetic separation into centre-of-mass and relative terms (per component), 1/mu = 1/me + 1/mp, a_H = a0 (1 + me/mp). |
| Result 78.5.1 | 78.5 | 21448 | Lean (eigen-equation); reading (integral identity) | `AMTO/Ch78_80.lean: section_78_4_family, result_78_5_1_radial, result_78_5_1_eigen` | Radial Laplacian of e^{-r/a} is (a^-2 - 2/(ar)) e^{-r/a}; at a = a_H the 1/r terms cancel and H psi = E1 psi with E1 = -mu kappa^2/(2 hbar^2); family identity (s-1)^2/s^2. The completed-square integral identity (integration by parts in R^3 over the Coulomb form domain) and the radial form of the 3D Laplacian checked by reading. |
| Result 79.7.1 | 79.7 | 21723 | reading | read in full (see note) | Consequence of the divergence theorem (net boundary flux of a divergence-free velocity is zero) and modelling remarks; correct; not formalized. |
| Result 79.9.1 | 79.9 | 21760 | Lean | `AMTO/Ch78_80.lean: result_79_9_1` | Unique profile with mu U = -G and U(+-h)=0 is G/(2mu)(h^2-y^2); centre speed Gh^2/(2mu). Parcel and layer sentences interpretive. |
| Result 80.5.2 | 80.5 | 21919 | Lean | `AMTO/Ch78_80.lean: result_80_5_2` | phi = mu U^2 = G^2 y^2/mu; D = 2G^2h^3/(3mu) = G J with J = 2Gh^3/(3mu). Positivity of phi as a sum of squares is immediate. |
| Result 80.8.1 | 80.8 | 22009 | Lean (minimum and value); reading (uniqueness) | `AMTO/Ch78_80.lean: result_80_8_1, result_80_8_1_value` | For every admissible variation (zero at walls, zero flux) the dissipation increases by mu times the integral of (eta prime)^2, by integration by parts; D_min = 3 mu J^2/(2h^3). Uniqueness (equality forces eta = 0) by reading. |
| Result 80.10.1 | 80.10 | 22065 | Lean | `AMTO/Ch78_80.lean: result_80_10_1, result_80_10_1_table` | F[U+eta] - F[U] = (mu/2) integral of (eta prime)^2 for every wall-zero variation; the scaling table (factors 8 and 2) verified. Uniqueness and the Stokes remarks by reading. |
| Result 82.7.1 | 82.7 | 22516 | Lean; computation (decimals) | `AMTO/Ch82_93.lean: result_82_7_1` | omega_n = n omega_1; slope pi A/L; energy lambda L A^2 omega_1^2/4 = 2.5e-5 pi^2 J exactly; decimals 0.00314 and 0.247 mJ by computation. |
| Result 82.10.2 | 82.10 | 22582 | Lean | `AMTO/Ch82_93.lean: result_82_10_2` | A symmetry commuting with the operator maps each eigenspace into itself. Nodal-pattern sentences interpretive. |
| Result 83.4.1 | 83.4 | 22690 | Lean | `AMTO/Ch82_93.lean: result_83_4_1` | Derivative 2 Omega (2m^2 Omega^2 + c^2 - 2mk); for c^2 \< 2mk the minimum of the squared denominator over Omega^2 >= 0 is at k/m - c^2/(2m^2); otherwise it increases for Omega > 0 (maximum at zero frequency). |
| Result 84.6.1 | 84.6 | 23013 | Lean | `AMTO/Ch82_93.lean: result_84_6_1` | Curvature 2 a0 eps at the ordered minimum versus -a0 eps at phi = 0; xi = sqrt(c0/(2 a0 eps)) = xi0 eps^(-1/2), nu = 1/2. Remarks on connected versus unconnected correlations interpretive. |
| Result 93.9.2 | 93.9 | 24837 | Lean | `AMTO/Ch82_93.lean: result_93_9_2_bounded, _unbounded, _poles` | BIBO stable iff \|g\| \< 1: bound B/(1-\|g\|) for \|g\| \< 1; for \|g\| >= 1 a bounded sign-pattern input gives \|y[jN]\| >= j+1; poles z^N = g have \|z\| = \|g\|^(1/N). |
| Result 113.3.1 (G21) | 113.3 | 28604 | Lean | `AMTO/Ch113_127.lean: result_113_3_1, result_113_3_1_example` | With a = A t^alpha f, b = B t^-beta g, f,g -> 1: a^r b = A^r B t^(r alpha - beta) f^r g; limit A^r B (finite positive) when r alpha = beta, 0 when > 0, +infinity when \< 0; example 3 \* 2^(3/2) exactly. |
| Result 114.9.1 | 114.9 | 28954 | Lean | `AMTO/Ch113_127.lean: result_114_9_1` | Feasible pair in [L,U]^2 with product K iff L^2 \<= K \<= U^2 (0 \<= L); reversal preserves feasibility. |
| Result 116.2.1 (G14) | 116.2 | 29238 | Lean | `AMTO/Ch113_127.lean: result_116_2_1` | The six-rule table (dependence on each input, recovery of the ordered pair) by decide. |
| Result 116.3.2 (G15) | 116.3 | 29265 | Lean | `AMTO/Ch113_127.lean: result_116_3_2` | Zero contrast iff additive F = f(a)+g(b) on the square; squared sum contrast 2. |
| Result 118.8.1 (G22) | 118.8 | 29755 | Lean | `AMTO/Ch113_127.lean: result_118_8_1_normalize, result_118_8_1_separation` | Normalization u = r/r\*, tau = mu t gives du/dtau = u(1-u^2); two points on the circle keep distance 2 r\* \|sin(dtheta/2)\|. Phase-restoration remarks interpretive. |
| Result 119.7.1 | 119.7 | 29948 | Lean | `AMTO/Ch113_127.lean: result_119_7_1, result_119_7_1_affine` | g = f + c prod(x - x_j) agrees exactly at the samples and differs elsewhere; two distinct points determine an affine rule. |
| Result 127.7.1 | 127.7 | 31350 | Lean (formulas); reading (transfer of minimality) | `AMTO/Ch113_127.lean: result_127_7_1` | v\* has integral W, zero endpoints, cost 12W^2/T^3, state z\* = W(3(t/T)^2 - 2(t/T)^3) with z\* prime = v\*. Minimality and uniqueness transfer from 80.8.1 through the stated bijection; the same integration-by-parts argument as result_80_8_1 applies, checked by reading. |
