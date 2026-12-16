# Do all neighboring intervals tell the whole story?

This is a classroom exercise with invented reviewers and sample data.

- **Opened by** the proposer
- **State** awaiting an independent check
- **Next handoff** The reviewer should check what happens at the circular seam.
  Try the closed intervals [8, 12] and [2, 4] on a circle of ten ticks.
  Record the shared tick before changing the checker.

## Proposal

Sort the centers in decreasing order. Compare the lower endpoint of each interval to the upper endpoint of the next. If the difference is positive every time, conclude that all intervals are disjoint.

## Independent check

Write your answer first. Then compare it to the seam test in [the tests](../tests/test_examples.py).

## Decision

Open. A revised rule needs a fresh review.
