# A check that can catch a lucky guess

When the two journeys look identical to a deterministic traveler, the
traveler makes the same choice for both. Bay succeeds once. Cove succeeds
once. Distinguishing two states requires one bit in this toy problem.
A visible marker on a shared map could supply it. A receipt naming the
first stop could also supply it.

| Experiment | After Alder | After Birch | Correct |
| --- | --- | --- | --- |
| Always choose Bay | Bay | Bay | 1 of 2 |
| Follow an accurate receipt | Bay | Cove | 2 of 2 |
| Follow exchanged labels | Cove | Bay | 0 of 2 |

Swap labels only in the toy example. A real system should reject a receipt
that belongs to a different task. Even an accurate receipt has a cost.
This example counts correct choices only.

Now make both routes end at Bay. A constant answer succeeds twice. This is
a poor test of whether a replacement used the information. The contrast
between the two maps is what makes the exercise useful.

From this folder, run the following with Python 3.10 or newer.

```sh
python3 replay.py
```

Expected rows are `different stops 1 2 0` and `same stop 2 2 2`.
The columns are the best fixed choice, an accurate receipt and exchanged
labels. The program enumerates rules. It measures no model or person.

## Try another setting

An editor gets a two-scene manuscript and the request “Continue where the
last editor stopped.” What if the existing document already marks the
unfinished scene? What if the previous editor rejected a draft without
changing the manuscript? In which case could the same visible document
stand for two different next steps?

Write your own pair. Compare at the same budget. Keep a short record of
where the travel analogy failed. See [how the original Explorer proposed
the control](https://github.com/jasonelias144-svg/policy-handbook/blob/main/standards/round-table.md#what-the-explorer-added).
