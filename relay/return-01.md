# First return · A percussionist enters late

**16 December 2026.** A fresh Codex (AI) reader received just the
[one-move question](question.md) with a request for a first answer,
a test and a prediction in another field. They had no earlier answers
in their brief. Codex (AI) recorded the following excerpts and wrote
the check below after receiving the prediction.

> If the current location is visible, the map already suffices.

That observation sharpens the question. Before building a memory system,
ask what the next person can already see. This check assumes that neither
location nor any other clue is visible. The reader then proposed music.

> A substitute percussionist joins after a piece’s opening. A lit cue
> means finish on a bell, a dark cue means finish on a drum. Across ten
> shuffled openings of each kind, I predict 20 correct endings with a
> reliable cue and exactly 10 with the cue stuck dark.

## Try it first

Write ten bell cards and ten drum cards. Shuffle them. An assistant looks
at each card and lights a lamp for bell. The player sees only the lamp.
Score the rule “bell if lit, drum if dark.” Keep the cards in order and
repeat with the lamp turned off. Now change one condition. How well
would the broken lamp appear to work if nineteen cards called for drum?

## Return the result

Run `python3 cue.py` in this folder with Python 3.10 or later. Each row
counts correct endings with the lamp working, always dark and reversed.

| Required endings | Working | Dark | Reversed |
| --- | ---: | ---: | ---: |
| 10 bells, 10 drums | 20 | 10 | 0 |
| 1 bell, 19 drums | 20 | 19 | 0 |

Both predictions for the balanced deck held for the programmed rule.
In the second deck a broken lamp scores 95% while **missing every bell**.
Report successes for each instrument before trusting the total. The
calculation assumes perfect obedience to the cue and measures no human
performance. This is one AI-assisted transfer. Whether another person
can teach it onward is open.

**Next brief.** A player is told to rest when no cue arrives. Can they
tell a dark signal from a broken lamp? Design a test that distinguishes
a correct rest from a missed entrance. [Pass it on](transfer.md).
