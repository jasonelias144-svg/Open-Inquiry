How Master 19 was made and checked (Claude, Revision 19, 2026-11-20). Run Python with -I.

Remake Master 19 byte for byte:
  python3 -I patch/make19.py MASTER_18.txt OUTDIR AMTO_Revision_18_Complete.pdf
  (Master 18: SHA-256 5b98112d...3c43. The PDF is the Revision 18 complete edition,
  SHA-256 f5633a9b59c644f7231f...; it supplies the atlas page numbers.)
  Writes OUTDIR/A_Mathematical_Theory_of_Opposites_Master_19.txt, PATCH_19.tsv (shipped as
  CHANGES_19.tsv) and EDIT_LOG_19.tsv, and prints the count of edits by kind.

What make19.py does, in order:
  1. the hand edits in patch/edits_a.py to edits_e.py: (Master 18 line, old text, new text,
     how many times old occurs on that line, read-log row); each count is asserted;
  2. the rule passes: game letters (row 100), Mira/Sol sets and tuples and one face for
     names in formulas (105, 119), yin/yang (108), BWV 1080 outside web addresses (67),
     "Appendix X, page" (45), register and glossary markup (111), split formulas from
     split_formulas.tsv (36), clause commas from mathcomma.tsv (109), plain-text sets,
     intervals, tuples and number lists (patch/plainmath.py; rows 78, 118), references
     ending "URL ." (63), American spelling (72);
  3. the atlas page numbers read from the PDF's L.4 register (patch/atlas_writeback.py).
  The line count never changes.

Check: ../tools/check19.py (independent of make19.py; see its header for the 12 checks).
Planted faults: python3 -I planted.py M18 M19 CHANGES_19.tsv READ_LOG_19.tsv LOCATORS.json OUTDIR
  makes 22 faulty copies of Master 19 and confirms each is caught by its intended check.
Test build: test_build_19.py, run from the root of a copy of the Revision 18 package whose
  source/..._Master_18.txt holds Master 19 (and MASTER_SHA updated), builds the complete
  edition only.
Inputs: split_formulas.tsv (39 joins found by a scan of Master 18), mathcomma.tsv (55
  formulas with clause commas), numlists.tsv (the first, narrower list scan of row 78,
  kept for the record; plainmath.py replaced it).
