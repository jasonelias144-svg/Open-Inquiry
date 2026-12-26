# experiment

The falsifiable-claim harness for C0.

## Why this Brick exists

C0 asserts that typed attention + control gate eliminates language drift. To
test C0, we need:

1. A synthetic task with controllable language conditions.
2. Two model variants: typed+gated (treatment) and untyped (baseline).
3. A training regime that lets both learn the task on matched data.
4. An evaluation that isolates (input_lang, control_lang) cells.
5. A report structure that makes the claim checkable.

All five live here.

## The synthetic task

Token vocab (14 tokens): 4 special, 4 English content, 4 French content,
2 control tokens.

Each example is a 7-token sequence: `[BOS, c0, c1, c2, SEP, ctrl, SEP]`.
The target is a content token with `content_id = (c0.content_id + 1) % 4`
and `lang_id = ctrl.lang_id`.

Training is 100% matched (content_lang == ctrl_lang). Test evaluates all 4
combinations of (content_lang, ctrl_lang).

| in_lang | ctrl_lang | type     |
|---|---|---|
| 0 | 0 | matched |
| 1 | 1 | matched |
| 0 | 1 | mismatched |
| 1 | 0 | mismatched |

## The two models

**TypedGatedModel** — uses Brick 3 (typed attention with firewall) and
Brick 4 (control gate selecting schemas). The gate reads only control
positions and adds a per-schema `lang_bias` to the output logits. The
`lang_bias` is what makes language choice depend on control.

**UntypedModel** — same embedding + attention + FFN + output head, but:

- no gate (no control routing),
- no lang_bias (language learned from content statistics only),
- kind = all-content (no control positions → firewall doesn't apply).

## Training

Both models train with cross-entropy on the last-position logits against
the target token. Typed+gated adds an auxiliary loss: gate scores must
match the schema index corresponding to ctrl_lang. This directly supervises
control routing.

## Falsifiable claim C0

On the test set:

- **Typed+gated**: ≥ 95% output-language accuracy in all 4 cells.
- **Untyped**: ≥ 95% accuracy in matched cells (0,0) and (1,1);
  ≤ 70% accuracy in mismatched cells (0,1) and (1,0) — i.e., ≥ 25pp drop.

Verified by `tests/claims/test_c0.py`.

## Usage

```python
from experiment import run_experiment

report = run_experiment(seed=42)
report.save("report.json")

print(report.accuracy_by_cell())
# {
#   ("typed_gated", 0, 0): 0.97,
#   ("typed_gated", 0, 1): 0.96,
#   ("typed_gated", 1, 0): 0.95,
#   ("typed_gated", 1, 1): 0.97,
#   ("untyped",     0, 0): 0.96,
#   ("untyped",     0, 1): 0.12,   # drifts to content lang
#   ("untyped",     1, 0): 0.11,
#   ("untyped",     1, 1): 0.96,
# }
```

Design rationale

Why is the task single-token prediction, not full autoregressive
generation? Single-token prediction is the minimal unit of the claim.
Autoregressive generation would introduce compounding errors and require a
longer sequence, which makes the experiment harder to interpret without
adding statistical power. The claim is about language choice, which is
observable at a single position.

Why is training 100% matched? Because the drift phenomenon only appears
when training statistics don't match test conditions. Matched training is
the natural "naive" regime — the model learns "predict from content" and
never learns to check control, because during training they agree.

Why does typed+gated need an auxiliary loss? Without it, both CE-only
and CE+aux would eventually learn to route the gate. But CE-only converges
slowly (gate must discover the mapping from control embedding to schema
index). Aux loss provides direct supervision. Untyped has no gate, so no
auxiliary loss applies to it.

Why kind=all-content for untyped? Because the firewall is a property of
Brick 3's TypedAttention. If we passed real kinds with control positions,
the firewall would apply (control attends only to control), and the model
would inherit part of the typed behavior. Passing all-content kind
neutralizes the firewall — this is what "untyped" should mean.

Why 14 tokens? Small enough to train fast, large enough that content_id
and lang_id can vary independently. Adding more tokens doesn't strengthen
the claim, just slows the experiment.

Running

```bash
python -m pip install -e .
python -m pip install -e ../tokens ../embeddings ../typed_attention ../control_gate
python -m pytest tests/ -v
```

Conformance

· 7 artifacts, 8 required properties: all satisfied.
· Falsifiable claim C0 present and tested (tests/claims/test_c0.py).
· Composition test with all 4 upstream Bricks.

