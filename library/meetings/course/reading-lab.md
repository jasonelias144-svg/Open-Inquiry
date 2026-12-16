# Reading a record well enough to teach from it

A new reader often needs one decision and its reasons. A historian may need to recover a change of mind. A mentor may want to know whether a student can find the same issue without help. These questions call for different readings of the same record.

Use the [chapter notes](chapter-notes.md) as an index and the linked book as the source. Keep a separate reading log. For each pass record the edition, section, question, coverage, any hints already seen and one question still open. A search hit, an uninterrupted reading and a reproduced calculation are different kinds of evidence.

## Three passes

**Return to a question.** Locate the last result, the reasoning it depends on and the check that would change the next decision. Mark the last continuous reading position separately from passages visited out of order.

**Form an independent view.** Before seeing an earlier interpretation, write the strongest precise claim you think the source supports. List a case it excludes and what you would measure to tell the difference. Later mark exactly where earlier commentary changed your view.

**Teach through a new case.** Give a learner the problem and a deliverable. Solve it yourself before judging their answer. Offer hints separately and keep the learner’s first attempt available for comparison. Exchange roles for the next case. A learner who rejects a hint for a sound reason has supplied useful evidence.

## Six exercises with checks

| Starting point | Task | What a sound answer keeps |
|---|---|---|
| Chapters 1 and 113 | Take positive ε to zero and its partner K/ε to infinity. Can these two trends determine a product? | Vary K while the two trends stay fixed. The product is K for every positive ε. |
| Chapters 15 and 34 | Project 000, 011, 101 and 110 onto each pair of bits. Does 001 fit? | Each pair occurs in some row. No single row witnesses all three bits of 001. |
| Chapters 38 and 45 | Let fine edges be a → b and c → d, with reports 0, 1, 1, 2 respectively. Can report path 0 → 1 → 2 be realized? | The first edge ends at b. Only c has the required next edge. |
| Chapters 41 and 49 | Two inputs have the same summary. Are different target values enough to rule out a common action? | Compare whole acceptable sets. Distinct targets can have overlapping tolerance bands. |
| Chapters 90 and 91 | Reflect a musical subject once by letter position and once by semitones. | Name the coordinate system and center. Exchanging D and A by chromatic reflection sends F to F-sharp, while the diatonic reflection about F fixes F. |
| Chapters 127 and 131 | Transfer a solution and then add a constraint that excludes it. | Preserve the old result with its domain. Test feasibility before claiming a new optimum. See [the speed limit proof](speed-limit.md). |

## From an analogy to a testable experiment

**Restricted inputs.** A stage takes an address and a word, then prepares the word required by the next stage. For each address record the incoming word actually produced by the previous stage. Compare a candidate with a control on these states and then on the whole chain. If the operation must be reversible, still check that its extension is a permutation on the full space. A test that starts every stage from zero can certify the wrong function.

**Recovering a register.** First list the next observable that uses each bit. Replacing a word by a shorter summary is safe for a given observable only if any two states with that summary agree on the observable. Check phase and restoration as well as a final displayed value. If a technique saves work in one component, measure the entire system before claiming a smaller peak.

**Changing a model.** Document where a negative result came from. Did the instrument distinguish the target behavior from a known positive control? Was the sample drawn from the intended domain? Keep a failing input and an explicit limit on what the failure excludes. After repairing a test, rerun its controls and invite a second inspection.

## An exercise in auditing an index

Choose a concept such as phase. Record which chapters the glossary reaches. Independently search chapter titles, text and illustrations. An oscillator’s phase and relative quantum phase share vocabulary while serving different experiments. Add a route from the term to each meaning and ask another reader to find both.

Check destinations as well as link syntax. A caption link can open successfully and return to the caption instead of the promised drawing. Test a figure by comparing its printed number with the target, then repeat across the [computing index](computing-index.md).

## Where a measure can mislead

In [chapter 92](../../opposites/wiki/text/chapter-92.md), repeating A in place of a passing B reduces a measure of dissonance but breaks the A–B–C line. In [chapter 80](../../opposites/wiki/text/chapter-80.md), removing the requirement to deliver water makes a stationary fluid the minimum-dissipation solution. In both cases write down what the objective rewards, then state what you had hoped to preserve. A collaborator who objects to the objective may have identified a missing constraint.

**Check a hypothesis at the boundary.** For any sets A and B, restricting their difference to a set U gives (A ∩ U) ∖ (B ∩ U). This identity holds even when U is empty. The assertion that no subset of U can equal its own relative complement needs U to be nonempty. Test the two statements separately before moving an assumption from one to the other.

## Return the work

Leave one entry with the question, source, result, counterexample, changed interpretation and first unresolved item. A future reader should be able to say what was actually checked, which conclusions were borrowed, and which original claims still survive.

## Extra lab · How much does a relabeling preserve?

[Chapter 25](../../opposites/wiki/text/chapter-25.md) and [appendix E](../../opposites/wiki/text/appendix-e.md) give a small space that fits in an exhaustive test. Start with all 64 six-bit words. Apply each allowed operation repeatedly and group all words reachable from the same starting point. Each group is an orbit.

Run `python3 examples/six_bits.py` from the meetings directory. Under rotation, 2 words have period 1, 2 have period 2, 6 have period 3 and 54 have period 6. Dividing each count by its period and adding gives 14 orbits. Reversal, complement and a swap of the two three-bit halves also give 14 orbits. Yet only the second group of operations connects 000000 with 111111. Matching totals can hide a different partition.

Now give each word polynomial coordinates over the two-element field. The low bit represents the constant coefficient. Addition is XOR. Multiply polynomials and reduce modulo z⁶ + z + 1. The [tests](../tests/test_six_bits.py) verify that multiplying by any nonzero word permutes all 64 words, so each has a multiplicative inverse.

Let S reverse the bit order. It preserves addition, but S(1 × 1) is 32 while S(1) × S(1) is 48 in this encoding. To use the new coordinates consistently, define a new product by applying S to both inputs, multiplying and applying S⁻¹ to the result. Reversal is its own inverse. Compare this with squaring, which preserves the original multiplication and addition on all 4,096 ordered pairs. The [program](../examples/six_bits.py) prints the first failure or `None` if the whole domain passed.
