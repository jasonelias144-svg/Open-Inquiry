import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from pipeline.split import split_text, to_markdown, assign_volumes, clean_citations, scan_artifacts
def ids(t, **r): return [c["title"] for c in split_text(t, r)[1]]
def test_chapter_n_lookahead(): assert ids("Chapter 1\n\nThe Way\n\ntext\nChapter 2\nNext\nx") == ["The Way", "Next"]
def test_chapter_with_title(): assert ids("CHAPTER IV. The Sea\nx\nChapter 5: Land\ny") == ["The Sea", "Land"]
def test_roman_and_hash(): assert ids("I. Start\nx\n# Second\ny") == ["Start", "Second"]
def test_allcaps_config(): assert ids("THE BEGINNING\nx\nTHE END\ny", allcaps_headings=True) == ["THE BEGINNING", "THE END"]
def test_allcaps_off_by_default(): assert ids("THE BEGINNING\nx") == ["Text"]
def test_ids_and_sections():
    ch = to_markdown(split_text("Chapter 1\nT\n1.1 A\nx\n1.2 B\ny")[1])
    assert ch[0]["md"].startswith("# Chapter 1 · T {#ch-001}") and "## 1.2 B {#ch-001-s02}" in ch[0]["md"]
def test_volumes():
    cs = assign_volumes([{"est_pages": 150} for _ in range(6)])
    assert [c["volume"] for c in cs] == [1, 1, 1, 2, 2, 2]
def test_volumes_by_printed_pages():
    pp = [120, 150, 140, 300, 90, 30, 410, 50]
    cs = assign_volumes([{"est_pages": 1, "print_pages": p} for p in pp], 400, key="print_pages")
    assert [c["volume"] for c in cs] == [1, 1, 1, 2, 2, 3, 3, 4]
    # volumes only break between chapters; every chapter lands in exactly one volume
def test_section_id_from_label():
    ch = to_markdown(split_text("Chapter 3\nT\n3.1 A\nx\n3.4 B\ny")[1])
    assert "{#ch-001-s04}" in ch[0]["md"]
def test_override_and_review():
    from pipeline.split import review
    ch = to_markdown(split_text("a\nb\nc\nd", forced={2: "B", 4: ""})[1])
    assert [c["title"] for c in ch] == ["B", "d"]
    ch = to_markdown(split_text("Chapter 1\nA\nx\nChapter 3\nC\ny")[1]); assert any("jumps 1 -> 3" in a for a in review(ch)[1])
def test_clean_citations():
    src = "Para one. The_Living_Codex.txt\n\nThe_Living_Codex.txt\n\nQuote.\u201d Living_Universal_Harmony.txt\nKeep notes.txt inside"
    out, rm = clean_citations(src)
    assert out.split("\n") == ["Para one.", "", "", "", "Quote.\u201d", "Keep notes.txt inside"]
    assert [(r["line"], r["kind"]) for r in rm] == [(1, "trailing"), (3, "standalone"), (5, "trailing")]
    assert [a["match"] for a in scan_artifacts(out)] == ["notes.txt"]
def test_part_label_kept_for_next_chapter():
    src = "PART I — ONE\n\nChapter 1\n\nFirst\n\nbody\n\nPART II — TWO\n\nChapter 2\n\nSecond\n\nx"
    chs = to_markdown(split_text(src)[1])
    assert [c["part"]["text"] for c in chs] == ["PART I — ONE", "PART II — TWO"]
    assert chs[1]["md"].startswith("[PART II — TWO]{.part-label}\n\n# Chapter 2 · Second {#ch-002}")
    assert "PART II" not in chs[0]["md"] and chs[0]["title"] == "First"
def test_numbered_headings_ids_unchanged():
    chs = to_markdown(split_text("Chapter 12\n\nTitle\n\n12.3 Sub\n\ntext words")[1])
    md = chs[0]["md"]
    assert "# Chapter 12 · Title {#ch-001}" in md and "## 12.3 Sub {#ch-001-s03}" in md
    assert chs[0]["title"] == "Title" and chs[0]["sections"][0]["id"] == "ch-001-s03"
    assert chs[0]["words"] == 6   # same as before F3 (markers counted as before); store count excludes added "Chapter 12 ·" and "12.3"
# Opt-in book rules: unnumbered and lettered units, part units, TeX math (defaults unchanged)
BOOK_RULES = {"chapter_patterns": [r"^CHAPTER\s+(?P<num>\d+)$", r"^(?P<label>APPENDIX\s+[A-Z])$", r"^(?P<title>INTRODUCTION)$"],
              "unnumbered_units": True, "part_units": True, "tex_math": True,
              "section_pattern": r"^(?P<ch>\d+|[A-Z])\.(?P<sec>\d+)\s+(?P<title>.+)$"}
def test_units_labels_and_parts():
    src = ("INTRODUCTION\n\nintro text\n\nPART I — ONE\n\nPart one intro.\n\nCHAPTER 1\nFIRST\n\n1.1 A\n\nx\n\n"
           "Chapter 5 names a mode.\n\nPART XII\nTWELVE\n\nPart twelve intro.\n\nCHAPTER 2\nSECOND\n\ny\n\nAPPENDIX A\nATLAS\n\nA.1 Entry\n\nz")
    chs = to_markdown(split_text(src, BOOK_RULES)[1], BOOK_RULES)
    heads = [c["md"].split("\n", 1)[0] for c in chs]
    assert heads == ["# INTRODUCTION {#ch-001}", "# PART I — ONE {#ch-002}", "# Chapter 1 · FIRST {#ch-003}",
                     "# PART XII — TWELVE {#ch-004}", "# Chapter 2 · SECOND {#ch-005}", "# Appendix A · ATLAS {#ch-006}"]
    assert "Part one intro." in chs[1]["md"] and "Part one intro." not in chs[0]["md"]       # intro stays with its part
    assert "Chapter 5 names a mode." in chs[2]["md"]                                            # prose is not a heading
    assert "## A.1 Entry {#ch-006-s01}" in chs[5]["md"] and chs[5]["title"] == "ATLAS"
    assert chs[1]["kind"] == "part" and not chs[1].get("part") and not chs[2].get("part")      # no separate part label
    from pipeline.split import review
    assert not any("very short" in a for a in review(chs)[1] if "ch-002" in a or "ch-004" in a)
def test_tex_math():
    src = "CHAPTER 1\nT\n\nLet \\(x\\le 2\\) and X\\A hold.\n\n\\[\n\\frac{a}{b}=1,\n\\]\n\nend"
    md = to_markdown(split_text(src, BOOK_RULES)[1], BOOK_RULES)[0]["md"]
    assert "Let $x\\le 2$ and X\\\\A hold." in md                     # math unescaped; prose backslash escaped
    assert "$$\n\\frac{a}{b}=1,\n$$" in md and "\\[" not in md
    open_ = to_markdown(split_text("CHAPTER 1\nT\n\\[\nx", BOOK_RULES)[1], BOOK_RULES)
    from pipeline.split import review
    assert open_[0]["md"].rstrip().endswith("$$") and any("never closed" in a for a in review(open_)[1])
def test_defaults_unchanged_for_new_rules():
    md = to_markdown(split_text("Chapter 1\nT\n\nLet \\(x\\) be.\n\n\\[\ny\n\\]")[1])[0]["md"]
    assert "Let \\\\(x\\\\) be." in md and "\\\\[" in md and "$" not in md   # tex_math off: backslashes escaped as before
    chs = to_markdown(split_text("# Alpha\nx\n# Beta\ny")[1]); assert chs[1]["md"].startswith("# Chapter 2 · Beta")
def test_sections_match_chapter():
    r = {**BOOK_RULES, "sections_match_chapter": True}
    src = "CHAPTER 6\nSIX\n\n6.4 FOUR\n\nsettings 0,1,2,3,4 do not acquire a setting\n2.2 merely because of labels\n\n6.5 FIVE\n\nAPPENDIX B\nNOTES\n\nB.1 Begin\n\nx"
    chs = to_markdown(split_text(src, r)[1], r)
    assert [s["label"] for s in chs[0]["sections"]] == ["6.4", "6.5"] and "2.2 merely because" in chs[0]["md"]
    assert [s["label"] for s in chs[1]["sections"]] == ["B.1"]
    assert len(to_markdown(split_text(src, BOOK_RULES)[1], BOOK_RULES)[0]["sections"]) == 3   # off: old behaviour
def test_tex_rm_normalized():
    src = "CHAPTER 1\nT\n\nAt \\(r_{\\rm CM}\\) and\n\n\\[\nx_{\\rm net}=1\n\\]"
    md = to_markdown(split_text(src, BOOK_RULES)[1], BOOK_RULES)[0]["md"]
    assert "$r_{\\mathrm{CM}}$" in md and "x_{\\mathrm{net}}=1" in md and "\\rm" not in md
def test_volumes_at_chosen_lines():
    from pipeline.split import assign_volumes_at
    cs = assign_volumes_at([{"line": l} for l in (1, 5, 9, 14, 20)], [9, 20])
    assert [c["volume"] for c in cs] == [1, 1, 2, 2, 3]
    try: assign_volumes_at([{"line": 1}, {"line": 5}], [6]); assert False
    except ValueError as e: assert "[6]" in str(e)
def test_mermaid_as_edges():
    from pipeline.split import mermaid_edges
    r = {**BOOK_RULES, "mermaid_as_edges": True}
    src = 'CHAPTER 1\nT\n\n```mermaid\nflowchart TD\n    M["Mira"]\n    S["Sol"]\n    M -->|"sends-to"| S\n    S --- M\n```\n\nafter'
    md = to_markdown(split_text(src, r)[1], r)[0]["md"]
    assert "| Mira | → sends-to | Sol |" in md and "| Sol | — | Mira |" in md and "```" not in md and "after" in md
    assert mermaid_edges(["sequenceDiagram", "A->>B: hi"]) is None          # unsupported kinds stay as code
    kept = to_markdown(split_text("CHAPTER 1\nT\n\n```mermaid\npie\n```", r)[1], r)[0]["md"]
    assert "```mermaid\npie\n```" in kept
    off = to_markdown(split_text(src, BOOK_RULES)[1], BOOK_RULES)[0]["md"]; assert "```mermaid" in off
