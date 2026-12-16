# From lines to turns

Run `python3 index/demo.py` from the press directory. The small example in [demo.py](demo.py) checks three independent operations.

| Script | Input | What to test |
| --- | --- | --- |
| [queries.py](queries.py) | Prompts beginning with `::` | Are prompt lines covered exactly once? Which lines contain the reply? |
| [seams.py](seams.py) | Replies without prompts | Can blank lines or a closing and opening cue suggest where one reply ends? |
| [turns.py](turns.py) | A marked dialogue | Does each nonblank line have a unique place in the turn sequence? |

The example returns two prompts, one candidate boundary and three turns. Try removing one blank line between the unlabelled replies. Explain why this changes the boundary detector. A candidate boundary is a hypothesis. It cannot recover the missing words.

For your own permitted records, retain the original bytes. Position numbers only have a stable meaning against a fixed input. The original command-line entry points expect particular stage filenames, a checksum list, correction decisions and an independent reading ledger. Those inputs remain private. The demo calls the parsers directly using made-up lines. Its blank preamble preserves the original parser's starting offset. Only the demonstration is self-contained.
