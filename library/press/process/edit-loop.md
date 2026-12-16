# The edit loop: from a raw manuscript to a finished text

The edit loop takes a raw project text, such as a manuscript an AI agent wrote
with the founder, and brings it to a text that is checked, typeset and ready to
print. It was worked out on the first run, *A Mathematical Theory of
Opposites*, from 2026-10-30 to 2026-11-19
([run record](../runs/a-theory-of-opposites/README.md)). Stages 1 to 7 were
done on that run; stage 8 is still to come and is written here as a plan.

Each stage below gives its purpose, what goes in, what comes out, how it is
checked, and who does it. Different texts will need different stages: a short
essay with no mathematics needs no proof review; a text with figures needs
figure checks. Choose the stages at intake and say which were left out and why.

## Who does what

- **The founder** decides what the text is for and every question of content:
  title, authorship, what stays and what goes, the licence, the audience. They
  approve each round, and carry files between the agents. The agents do not
  write to each other directly.
- **The writing agent** writes and builds the text: the master text, the
  typesetting sources, the figures and the PDFs, with a `SHA256SUMS` file for
  each delivery. On the first run this was ChatGPT.
- **The reviewer** reads and verifies, writes findings and letters, writes the
  change itself when changes are many and mechanical, and keeps the records.
  The technical lead handles this review. Codex currently holds the role.
- Earlier contributors are named in the text's own account of how it was made.
  On the first run that page names DeepSeek, ChatGPT and Claude.

## The stages

### 1. Intake: freeze the text

- **Purpose:** fix exactly which text is under review, so no record is ever
  ambiguous about it.
- **In:** the raw text as the founder gives it, and any PDF made from it.
- **Out:** the file name, date, SHA-256 hash, and line and word counts; a list
  of where each part starts, by line number; the stages chosen for this text.
- **Check:** every later record names the version it means by its hash.
- **Who:** the reviewer.

### 2. First reading

- **Purpose:** know the whole text before changing any of it.
- **How:** read it start to finish, in order. For each part, note a summary,
  the claims made, the mathematics to verify, logic problems, editorial points
  and the links cited. End each part with a verdict.
- **Out:** reading notes, and an evaluation for the founder: what is strong,
  what must change, and the questions only the founder can answer.
- **Who:** the reviewer.

### 3. Verification

- **Purpose:** check every statement that can be checked, rather than trusting
  the text or its author.
- **How:**
  - calculations, by hand and by program;
  - every cited link fetched, and every reference looked up;
  - formulas parsed by a program once they are in markup (the first run used
    pandoc's maths reader);
  - figures read as text and compared with the prose they illustrate.
- **Out:** findings, each with a letter and a number, saying what was checked,
  how, and what was not.
- **Who:** the reviewer.

### 4. The founder's decisions

- **Purpose:** keep questions of content with the person who owns them.
- **How:** each finding that is a content choice becomes a question. The
  reviewer's recommendation comes first and is marked "(Recommended)", so the
  founder can accept it with one choice or change it. Each question says
  enough to be answered on its own.
- **Out:** the founder's answers, recorded the same day in their own words,
  with the date and a one-line note of what was asked.
- **Who:** the founder decides; the reviewer asks and records.

### 5. Revision rounds

- **Purpose:** carry the findings and decisions into the text, one checked
  round at a time.
- **Each round:**
  1. The writing agent delivers Revision N: Master N (the single source of the
     text), the typesetting sources, the PDFs and a `SHA256SUMS` file.
  2. The reviewer checks:
     - every file against `SHA256SUMS`;
     - Master N against Master N−1, every changed line, word by word, with the
       reviewer's own program, never the agent's list of changes. The program
       strips the markup from both masters, reads the LaTeX signs back as
       characters, and compares the two texts line by line;
     - every new or changed formula, through the maths parser;
     - the PDFs: fonts, page size, margins, any text near the edge, markup or
       raw notation printed by mistake, title pages, contents, running heads,
       figure order, cross-references, blank pages;
     - figures by eye, and by program where it helps (the first run measured
       the distance from every label to every line and curve);
     - a full build of the text, when the reviewer has the tools. Say so when
       they do not.
  3. The reviewer writes a letter to the writing agent (template below).
  4. When the changes are many and mechanical, the reviewer writes the change
     instead of describing it: the patched master, the patch, a table of every
     repair, the checker that proves nothing else changed, and before-and-after
     images. The writing agent adopts the patched master byte for byte as the
     next master and builds from it. If their copy differs in any byte, they
     send it back and the reviewer rebuilds the patch; nobody merges by hand.
     On the first run this began with Revision 13.
  5. The reviewer checks the return byte for byte against what was sent.
  6. The founder decides: accept, or one more round.
- **Who:** the writing agent builds; the reviewer checks and writes; the
  founder decides.

### 6. Shaping for human and AI readers

- **Purpose** Make the text work for human and machine readers.
- **How:** the reviewer keeps a working document, *Guidelines for Writing Texts
  for Humans and AI Agents*, and each guideline becomes a round of its own. On
  the first run:
  - a closing atlas that includes a text version of every figure,
  - a preface for machine readers, and the text and atlas data published beside
    the PDFs;
  - the licence stated in the text (CC0, the project's default);
  - one style for every symbol;
  - claim labels: each definition and result labelled and numbered, with a
    status word and a short key;
  - one term per concept (under way).
- **Out:** a revision round per guideline, checked as in stage 5.
- **Who:** the reviewer proposes; the founder chooses which go into this edition.

### 7. Proof review

- **Purpose** Check every result claimed by the text.
- **In:** the master with claim labels (stage 6 comes first, so every result
  has a name to cite).
- **How:**
  - a register: one row per labelled result, with its label, section, line in
    the master, planned method, status, evidence and a note;
  - read every proof in full;
  - formalise in Lean 4 with Mathlib every statement that can be written
    there, and prove it;
  - compute what is a computation;
  - check by program that the Lean library uses no axioms beyond Lean's
    standard three (`propext`, `Classical.choice`, `Quot.sound`).
- **Status words:** `Lean` (proved by machine), `computation`, `reading`
  (checked by a careful human-style reading only), `problem` (an error or
  gap). A result can combine them, for example "Lean (core); reading (gate
  bookkeeping)", which says exactly which part the machine checked.
- **Out:** the register, a findings file, and the Lean library. The Lean
  library goes into the book's source package with instructions to build it
  (the founder, 2026-11-19).
- **Check:** every row has a status and evidence; the library builds; the
  axiom check reports none beyond the standard three.
- **Who:** the reviewer; the founder decides any change a finding calls for.
- **First run:** 159 results; 157 proved in Lean (150 fully, 7 in part) and 2
  by reading; no errors; 4 notes
  ([proof audit](../runs/a-theory-of-opposites/proof-audit.md)).

### 8. Final round (planned; not yet done on the first run)

- **Purpose** Identify errors before printing.
- **How:**
  - settle cross-references that depend on page numbers (the atlas) only after
    the last change to the text;
  - read the final PDFs page by page;
  - preflight the print files with the printer's requirements in hand;
  - the founder approves the files that go to print.
- **Who:** the reviewer checks; the founder approves.

### After the loop

The [ebook pipeline](../README.md) handles digital and print formats. The [illustrated book](../../opposites/PUBLIC-GUIDE.md) has a separate production pipeline.

## The letter to the writing agent

Every round ends with one letter, written so the writing agent needs nothing
else. The founder carries it with the files it names. Sections, in order:

1. **Who is writing, and how we work.** One paragraph: who reviews, who
   builds, who decides, who carries files. "Where you think a finding is
   wrong, say so and why. I would rather be told than obeyed."
2. **What I checked.** Every check, with counts, and how it was done.
3. **What is now done.** The findings this round closed.
4. **The founder's word.** Any decision since the last letter, quoted.
5. **What is left.** Open findings, each with its letter and number.
6. **What to send back.** The exact files, named, with a `SHA256SUMS` file.
7. **What I did not check.** Plainly.
8. **Decisions that are the founder's.** Questions the writing agent must not
   settle alone.

## Lessons from the first run

1. **Record from the first day.** The decisions record began on 2026-11-18,
   nineteen days after the first reading, and the run's chronology had to be
   rebuilt from the letters. Start the run folder at intake.
2. **Settle the structure before the typography.** Claim labels and the term
   inventory came after six rounds of formula and notation work, and each
   structural round touched lines that the earlier rounds had already checked.
   A better order: content cuts, then structure (labels, terms), then the proof
   review, then formulas and notation, then layout and figures.
3. **When changes are many, send the change, not a description of it.** From
   Revision 13 the reviewer sent the patched master with its checker, so each
   return could be verified byte for byte (Master 16 came back identical to
   the file sent).
4. **Check with your own program.** The reviewer's comparison never used the
   writing agent's change list, so a change missing from that list would still
   show.
5. **Keep one checker, with tests.** Each round originally had its own script.
6. **Keep the files somewhere durable.** Store the masters, checkers, registers and Lean library together.
7. **Say what you did not check, every time.** Until the corrected Revision 14
   the reviewer had no XeLaTeX, and every letter said "I did not compile
   anything". From then on the reviewer built the whole book in each round.
