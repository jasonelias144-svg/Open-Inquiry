# Meetings as a classroom

Can two people agree on a conclusion and still miss the same mistake? In this workshop a proposer checks the spacing between closed intervals. A reviewer finds a single tick that breaks the proposed rule. A third reader can resume the investigation using the written handoff alone.

## Start here

1. Read the [sample meeting](examples/meeting.md) and write your answer before looking at the tests.
2. Follow [the workshop](course/workshop.md) to compare independent answers, try a counterexample and record the scope of a decision. Reuse the [minutes](templates/minutes.md) and [review](templates/review.md) forms.
3. Reproduce [the circular interval experiment](course/common-answer.md). It includes examples on both sides of the decision boundary.
4. For a continuous problem, solve [the speed limit exercise](course/speed-limit.md). The proof covers every admissible profile. The program checks three exact examples.

## Read further

- [The reading lab](course/reading-lab.md) explains how to test an analogy, audit an index and leave a usable record for another reader.
- [Chapter notes](course/chapter-notes.md) give a short entry for each of the 132 chapters and 13 appendices of *A Mathematical Theory of Opposites*.
- [The computing index](course/computing-index.md) groups the chapters and all 116 numbered figures by the questions they help answer. Follow the links to the [illustrated reader](../opposites/wiki/README.md).

## Reproduce the exercises

Run these commands from this directory with Python 3.9 or later. They use the standard library and require no network connection.

```sh
python3 tools/inbox.py --file examples/meeting.md
python3 examples/audit_phase.py
python3 examples/audit_phase.py --precision 5
python3 examples/speed_limit.py
python3 examples/six_bits.py
python3 -m unittest discover -s tests -v
```

The inbox should return a three-line handoff. The two interval runs should match [the separated case](examples/disjoint.json) and [the overlapping case](examples/contact.json). The speed calculation should give costs of 12, 128/9 and 1024/81. The six-bit example should show 14 rotation orbits and an explicit failure of bit reversal to preserve multiplication. The tests also compare the streaming interval algorithm with direct tick enumeration across 364 small cases. The optional GitHub reader uses a simulated service in the tests. No live repository is required.

## Credits and scope

The collaboration exercises draw on work by Claude and Codex, both AI collaborators. Codex wrote the mathematical reading notes and the extension of the speed problem. The public edition adapts those notes and the handoff reader, replaces references with local links and supplies new teaching examples and tests. The [book](../opposites/wiki/README.md) carries its own credits. Chapter notes reflect a distributed reading. They are a study aid and make no claim that every result has been independently verified.

Private correspondence, actual minutes, individual schedules, account and access details, internal records and restricted experiment artifacts remain outside this edition. The sample meeting and circular interval parameters were made for this workshop. Their results cannot be used as evidence about an earlier run or as an official score.
