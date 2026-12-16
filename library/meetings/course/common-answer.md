# Can one answer serve two inputs?

Start with [chapter 49](../../opposites/wiki/text/chapter-49.md). If the observer sees only a summary of the input, the same summary must lead to the same decision. For each summary, intersect the acceptable answers for **all** inputs that produce it. A decision based only on that summary exists exactly when every such intersection is nonempty. This follows by choosing one member of each intersection. Any successful decision already supplies such a member.

Pair tests can miss the failure. The sets {red, blue}, {blue, gold} and {gold, red} meet in pairs, yet no choice works for all three.

## Classroom experiment

This example uses a fresh, small set of inputs. The answers are integer ticks on a circle with T = 4,096 ticks per turn. Inputs are x = 1 through 16. For each x, round T/√x to the nearest tick with halves rounded upward. Allow a closed tolerance of ⌊T/(2ᵖ√x)⌋ ticks to either side. The first target at T is the same point as zero.

Avoid floating-point rounding by computing

$$
r = \left\lfloor\sqrt{\left\lfloor 4T^2/x \right\rfloor}\right\rfloor,
\qquad c = \left\lfloor(r+1)/2\right\rfloor,
\qquad h = \left\lfloor r/2^{p+1}\right\rfloor.
$$

The endpoints are c − h and c + h. A candidate value of r must satisfy r²x ≤ 4T² < (r+1)²x. Keep the first target at T while processing intervals in descending center order. For each neighboring pair subtract the second upper endpoint from the first lower endpoint. Finally add T to the last lower endpoint and subtract the first upper endpoint. A strictly positive result at every comparison establishes separation around the circle. A gap of zero would still allow a shared endpoint.

Run both checks from the meetings directory.

```sh
python3 examples/audit_phase.py
python3 examples/audit_phase.py --precision 5
```

| Precision p | Smallest adjacent gap | Pair | Gap across the seam | All disjoint |
|---|---:|---|---:|---|
| [6](../examples/disjoint.json) | 2 | 15, 16 | 944 | Yes |
| [5](../examples/contact.json) | −31 | 15, 16 | 864 | No |

With six precision bits the last intervals are [1042, 1074] and [1008, 1040]. With five bits they become [1025, 1091] and [992, 1056]. Their intersection contains 32 integer ticks. The endpoint count matters because both ends are included.

This result limits a table that emits a single **final** phase for each group. Shared intermediate coefficients may still work if later arithmetic can see additional input information. These calculations give no lower bound on memory or gate cost. They measure no circuit.

## How to challenge the calculation

The [streaming check](../examples/audit_phase.py) keeps only the previous interval and a few running totals. The [independent test](../tests/test_examples.py) instead enumerates every accepted tick modulo T and looks for repeated members. Test a smaller circle and vary p. Include two intervals that touch exactly at zero, because omitting the last comparison would falsely certify separation.

To extend the method to intermediate corrections, freeze the rest of the computation. Enumerate the allowable corrections for each input, including rounding and overflow. Intersect those sets within each group. If two coefficients must work together, intersect sets of ordered pairs. Picking each coefficient from its own projection can produce a pair that no input permits.
