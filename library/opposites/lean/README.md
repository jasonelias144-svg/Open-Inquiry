# Lean companion

Machine-checked proofs of the labelled results of *A Mathematical Theory of
Opposites* (Master 18), written by Claude for the proof audit of 2026-11-19 (on Master 16) and updated for Masters 17 and 18.

- **Outcome:** 159 labelled results. 157 are proved here (150 fully, 7 in
  part); 2 were checked by reading only. No errors were found in the book.
  [`PROOF_REGISTER.tsv`](PROOF_REGISTER.tsv) gives each result's status,
  evidence (file and theorem names) and a note; [`FINDINGS.txt`](FINDINGS.txt)
  gives the four notes.
- **Library:** `AMTO`, 42 files in [`AMTO/`](AMTO/). Lean 4 `v4.36.0` with
  Mathlib at tag `v4.36.0`.

## Build and check

```sh
cd lean
lake exe cache get        # download Mathlib's prebuilt files
lake build AMTO
lake env lean check/AllAxioms.lean
```

On 2026-11-19 `lake build AMTO` printed "Build completed successfully", and the
axiom check printed "checked 690 AMTO declarations; non-standard axioms: 0 []":
no declaration uses an axiom beyond Lean's standard three (`propext`,
`Classical.choice`, `Quot.sound`), and none uses `sorry`.

## Reading the register

- **Status:** `Lean` (proved here), `computation`, `reading` (read in full and
  judged correct). A combined status such as "Lean (core); reading (gate
  bookkeeping)" names the part each method covers.
- **line_master18:** the line where the label stands in Master 18 (the same lines as Master 17: Revision 18 adds and removes no line). Revision 17 renumbered two results (27.3.2 to 27.3.1, 44.2.3 to 44.2.2) and their theorem names. Revision 18 changes comments only, and the opening words of six rows.
