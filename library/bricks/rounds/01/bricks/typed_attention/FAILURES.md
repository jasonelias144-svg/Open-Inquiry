# Failure log

## F1 — Claim test needs to permute content, not just randomize

The claim is: "control output is invariant to content perturbation." An
initial claim test design was: run once with random x, run again with a
*different* random x, compare. This fails for the wrong reason — different
random x means different control values too, so of course output changes.

Correct design: hold control positions' values fixed; perturb only content
positions. This tests exactly what the claim says.

**Methodology observation:** Claim tests need precise statements of what is
held fixed and what is varied. "Invariant to X" is not enough; "invariant to
X when Y is held fixed" is the testable form. This should be a guideline in
§8.5: falsifiable claims should name what is perturbed and what is held
fixed.

## F2 — `masked_fill(-inf)` can produce NaN

`torch.softmax` over a row of all `-inf` values produces NaN. Our mask
guarantees the diagonal is always True (self-attention is always allowed by
the firewall), so no row is all-masked. But this is a *structural* invariant
of build_mask, not an enforced one.

Documented invariant: `mask[i, i] == True` for all i, therefore no row is
all-masked. A unit test verifies this for a battery of (kind, schema) pairs.

**Methodology observation:** A formal invariant in CONTRACT.md should be
tied to a specific test that verifies it, ideally with an obvious name. Here
the test is `test_mask_diagonal_always_true`.

## F3 — `return_weights=True` breaks strict type signature

`forward(x, kind, schema)` returns `Tensor`. `forward(x, kind, schema,
return_weights=True)` returns `(Tensor, Tensor)`. That's a Pythonic
convenience but not a clean type signature.

This is a common pattern in PyTorch (e.g., nn.TransformerEncoderLayer returns
either `out` or `(out, state)`). Standard, but worth noting.

**Methodology observation:** Contract tests should verify both return types
are correct (single Tensor when return_weights=False; 2-tuple when True).
