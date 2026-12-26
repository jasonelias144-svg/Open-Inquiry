# Failure log

## F1 — C0 may not hold under symmetric training recipes

Both models are trained with the same recipe except for the aux loss on
typed+gated. Fairness concern: if untyped had its own aux loss (e.g., on
learning to attend to control), it might also achieve drift-free behavior.

**Methodology observation:** The claim C0 is about architecture, not
training. But training regime is entangled with architecture (gate needs
aux supervision to learn; untyped has no such path). The cleanest test
would be: same training recipe for both, no aux loss, and see if the
architecture difference alone produces the claim. This is a direction for
the next iteration.

For this Brick, C0 is tested with the aux loss. The aux loss is documented
in the manifest's `known_limitations` so the reader can judge.

## F2 — Auxiliary loss is not part of a Brick's contract

`TypedGatedModel` has `forward_with_aux(ids, kind) -> (logits, gate_scores)`
that returns the gate's raw scores for auxiliary loss. But `gate_scores` is
a training-time artifact, not an inference-time output.

**Methodology observation:** Training-time-only outputs should be declared
in the contract as such, or moved to a separate "training interface" section
of the contract. §5 of the spec doesn't currently have a way to declare
"this output exists only during training". Future amendment: add a
`training_only_api_surface` field, or a convention for marking outputs as
training-only.

## F3 — Non-deterministic across platforms

`torch.manual_seed` gives determinism on a given build. Cross-platform
determinism (same result on Linux vs Mac) is not guaranteed by torch. C0's
claim test runs on the CI platform; results may differ on other platforms.

**Methodology observation:** The `hermetic` flag is about reproducibility in
the same environment. Cross-platform hermeticity is a harder claim. For
this experiment, we use `hermetic: true` (same env, same result) and note
that cross-platform reproducibility is not guaranteed.

## F4 — C0 requires both directions of the inequality

If the experiment finds both models drift, or neither drifts, then C0 is
falsified. The claim test should structure this as a full check:

- If typed+gated all-4-cells ≥ 95% AND untyped matched ≥ 95% AND untyped
  mismatched ≤ 70%: C0 **verified**.
- Otherwise: C0 **falsified**.

The claim test asserts the verification condition, and failure produces a
clear message about which sub-condition failed.

## F5 — Synthesizing the task without a third kind (SPECIAL)

Brick 3's `TypedKind` has only CONTENT and CONTROL. Special tokens (BOS,
SEP, PAD, EOS) are normalized to CONTENT. This means special tokens can
attend to control positions (when content_attends_control=True).

This is fine for the task — the model needs SEP to attend to control to
produce the right language output — but it's a design choice that
constrains future flexibility.

**Methodology observation:** The `kind` vector is a per-position attribute,
not a per-token-type attribute. This means BOS at position 0 (which is
special) is typed as content — it's treated the same as a content token.
If we wanted special tokens to have different attention behavior, we would
need a third kind. Recorded as an open question in `brick.yaml`.
