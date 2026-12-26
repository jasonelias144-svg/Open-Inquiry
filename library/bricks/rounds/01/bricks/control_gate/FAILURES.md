# Failure log

## F1 — Tie-breaking not formally guaranteed by torch

`torch.topk` selects the top-K values and their indices. For ties, PyTorch's
documentation says behavior is "unspecified". In practice, PyTorch 2.x
returns the lower index for ties (deterministic on a given build). The
contract declares "lower schema index wins" and the claim relies on it.

**Methodology observation:** "unspecified" behaviors from external libraries
should be documented in the manifest's `known_limitations` (they are). A
future extension to §5 (the contract) could include a "external-dependency
assumptions" section that lists non-guaranteed behaviors the Brick relies on.

## F2 — Load-balancing with top_k > 1

The Switch Transformer load-balance loss is naturally top-1: each token goes
to exactly one expert, and the fraction of tokens going to expert i is
`f_i = (1/T) · #(tokens where argmax = i)`. For top_k > 1, a token goes to
multiple experts, and "fraction of tokens going to i" is ambiguous.

Resolution: for aux_loss only, we use top-1 routing fraction (the top-1
selected schema for each token). The other selected schemas are ignored for
the balance loss.

**Methodology observation:** For the experiment, this is acceptable. If top_k
> 1 turns out to be important, this needs generalization. Recorded as an
`open_question` in the manifest.

## F3 — Claim test needs Brick 3 to actually hold

The falsifiable claim of Brick 4 ("schema selection invariant to content
perturbation") requires Brick 3's firewall to hold. If Brick 3 were broken,
this test would fail for the wrong reason. Conversely, if Brick 3's tests
pass and Brick 4's tests pass, the composed claim is verified.

**Methodology observation:** Claim tests in dependent Bricks should note which
upstream claims they depend on. A future methodology section could formalize
this as a "claim dependency graph" — if Brick 4's claim depends on Brick 3's
claim, that dependency should be declared in the manifest.
