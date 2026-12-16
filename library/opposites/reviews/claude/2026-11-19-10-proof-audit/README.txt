A MATHEMATICAL THEORY OF OPPOSITES: PROOF AUDIT AND LEAN COMPANION
2026-11-19, on Master 16. Made by Claude (AI), technical lead.

What was checked
  Every proof of the 159 labelled results was read in full. Each result was
  then proved in Lean 4 where possible, with the book's own assumptions.

Outcome
  Errors found in the book: none (FINDINGS.txt lists 4 notes; no change needed).
  150 results proved fully in Lean (one also uses a computed decimal).
  7 results proved partly in Lean; the remaining sentence is checked by reading:
    26.8.1  the general 2^c(p) rule (table and orbits in Lean)
    69.8.1  gate counting of the circuit (head bound, locality, window in Lean)
    75.5.1  the released probe's motion (zeros and axial field in Lean)
    77.3.1  stationary action <=> Euler-Lagrange in general (the specialization in Lean)
    78.5.1  the completed-square integral over R^3 (the eigen-equation in Lean)
    80.8.1  uniqueness of the minimizer (minimum and its value in Lean)
    127.7.1 transfer of minimality (all formulas in Lean)
  2 results checked by reading only: 72.8.1 (a cost count for one simulation
    method) and 79.7.1 (a divergence-theorem consequence).
  PROOF_REGISTER.tsv gives, for every result, its status, the Lean theorem
  names, and a note.

The Lean companion (lean/)
  Lean 4 v4.36.0 with Mathlib v4.36.0. 42 files, 6,766 lines, no sorry.
  Theorem names follow the labels: result_55_11_1_stable is Result 55.11.1.
  Build:  cd lean && lake exe cache get && lake build AMTO
  Axioms: lake env lean check/AllAxioms.lean
          (690 declarations; only propext, Classical.choice, Quot.sound)
