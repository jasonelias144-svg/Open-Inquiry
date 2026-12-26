# typed_attention

Typed attention with a control/content firewall.

## Why this Brick exists

The project's falsifiable claim C0 (language drift under a typed firewall)
requires a single architectural primitive: attention whose edges are typed.
Control positions (`CONTROL`) attend only to control positions — a structural
firewall. Content positions (`CONTENT`) attend to content positions, and to
control positions iff the schema permits it.

This Brick is the primitive. It is:

- the type system for edges (`CONTENT` vs `CONTROL`),
- the mask builder (firewall + causal + permission rules),
- the attention module itself.

It is *not*:

- the router over schemas (Brick 4),
- the composite model (Brick 5),
- the claim test (also in this Brick, but the claim is about the firewall,
  not the router or the composite model).

## The firewall, visually

Positions `0..T-1`, kinds `k[0..T-1]` in `{content, control}`.
```

```
             attends to
          ctrl   content
   ctrl    YES    NO        ← firewall: control never attends content
```

kind[i] content schema YES/NO    ← schema decides

```

Concretely, for a query row `i`:

- `k[i] = control`: mask[i, j] = True iff `k[j] = control` (and j <= i if
  causal). The row for i has True only in columns that are control.
- `k[i] = content`: mask[i, j] = True iff `k[j] = content` OR
  (`k[j] = control` AND `schema.content_attends_control`).

## Public API

### `AttentionSchema(name, content_attends_control, causal, wiring=BOTH)`
Frozen dataclass. `content_attends_control` decides whether content positions
can attend to control positions. `causal` blocks j > i. `wiring` is metadata
about the downstream stream (used by Brick 4).

### `SchemaRegistry(schemas)`
Immutable registry. `get(name)`, `names()`, `all()`.

### `TypedKind` (enum), `normalize_kind(kind)`
Normalization accepts strings, `TypedKind`, or objects with a `.value`
attribute (e.g., Brick 1's `TokenKind`). Anything that isn't `"control"`
normalizes to `"content"`.

### `build_mask(kind, schema) -> BoolTensor(T, T)`
The effective mask. Firewall rule enforced, causal flag applied.

### `TypedAttention(d_model, n_heads)`
Standard multi-head attention with `W_Q, W_K, W_V, W_O`, but forward takes
`kind` and `schema` in addition to `x`. Optionally returns attention weights.

## Usage

```python
import torch
from typed_attention import (
    AttentionSchema, TypedAttention, TypedKind, Wiring,
)

attn = TypedAttention(d_model=16, n_heads=4)
schema = AttentionSchema(
    name="content_sees_control",
    content_attends_control=True,
    causal=False,
    wiring=Wiring.BOTH,
)
x = torch.randn(1, 6, 16)
kind = [TypedKind.CONTENT, TypedKind.CONTENT, TypedKind.CONTROL,
        TypedKind.CONTENT, TypedKind.CONTROL, TypedKind.CONTENT]
out, weights = attn(x, kind, schema, return_weights=True)
assert out.shape == (1, 6, 16)
assert weights.shape == (1, 4, 6, 6)
# Firewall check: control rows have zero weight on content columns
# (query at position 2 or 4, columns at 0, 1, 3, 5 are content)
assert weights[0, :, 2, [0, 1, 3, 5]].abs().max() < 1e-6
assert weights[0, :, 4, [0, 1, 3, 5]].abs().max() < 1e-6
```

Composition with Brick 2

```python
from embeddings import Embedding
from typed_attention import AttentionSchema, TypedAttention

emb = Embedding(vocab_size=32, d_model=16, max_len=16, padding_idx=0)
attn = TypedAttention(d_model=16, n_heads=4)

ids = torch.tensor([[1, 10, 30, 2]])         # bos, cat, respond_en, eos
x = emb(ids)                                  # (1, 4, 16)
kind = ["content", "content", "control", "content"]
out = attn(x, kind, schema)
assert out.shape == (1, 4, 16)
```

Design rationale

Why is the firewall in the mask builder, not in the attention module?
Because the mask is where the rule lives. build_mask is small, testable,
and the firewall property is verified at the mask level. The attention module
just consumes the mask. Separation of concerns: build the mask, test the
mask, apply the mask.

Why is TypedKind an enum at all, and why accept TokenKind from Brick 1?
The enum gives a stable name for the two kinds. Accepting arbitrary objects
with a .value attribute means we don't force callers to import TypedKind
or convert TokenKind manually — TokenKind.CONTROL from Brick 1 has
.value == "control" and normalizes correctly. This is a small convenience
that avoids a hard dependency on Brick 1 at the typed_attention boundary.

Why not require kind to be an enum-only?
Because strings are easier for tests and prototypes, and the only rule that
matters is "is this a control position or not". The enum is a convenience;
the string is the contract.

Why expose return_weights?
Brick 5 (experiment) will need attention weights for the claim test's
diagnostic output (e.g., "we see control rows have zero weight on content
columns — here are the actual weights"). Brick 5 also needs them for
interpretability. Doing it now, once, avoids retrofitting later.

Why is wiring metadata only, not enforced?
Enforcing wiring requires knowing the downstream streams (content stream vs
control stream vs both), which is the ControlGate's job (Brick 4). Keeping
wiring as metadata here means Brick 3 is self-contained; Brick 4 will read
the wiring and enforce routing.

Running tests

```bash
python -m pip install -e .
python -m pytest tests/ -v
```

Conformance

· 7 artifacts, 8 required properties: all satisfied.
· Falsifiable claim present and tested (tests/claims/test_firewall.py).
· Composition test with Brick 2 (tests/composition/).

