# Contract: control_gate

Reads the control stream of a typed-attention output and routes to one or more
schemas from a `SchemaRegistry` (Brick 3). The gate is content-blind: it
receives only the control state, never the content state. The falsifiable
claim is a composed property of Brick 3 + Brick 4.

## Structural contract

### Types
- `extract_control_state(h, kind) -> Tensor[B, D]` — pure function.
- `ControlGate(d_model, schema_registry, top_k=1, num_hidden=0)` — nn.Module.
- `GateOutput(scores, selected_indices, weights, aux_loss)` — result object.

### Errors
- `ValueError` on non-3D `h`, `len(kind) != T`, or no control positions.
- `ValueError` on `top_k < 1` or `top_k > n_schemas`.
- `ValueError` on `num_hidden < 0`.
- `ValueError` on `control_state` shape mismatch in `forward`.
- `TypeError` if `schema_registry` is not a `SchemaRegistry`.

### Immutability
- `ControlGate` parameters are mutated by training (standard).
- `SchemaRegistry` is read-only (Brick 3).

## Behavioral contract

### Preconditions
- `h`: `(B, T, D)` float tensor.
- `kind`: sequence of length `T`; entries normalizable to `"content"`/`"control"`.
- `control_state`: `(B, d_model)` float tensor.

### Postconditions
- `extract_control_state(h, kind)` returns `(B, D)` — mean over control positions.
- `forward(control_state)` returns `GateOutput`:
  - `scores`: `(B, N)` — pre-softmax gate logits over all N schemas.
  - `selected_indices`: `(B, top_k)` int64 — indices into `schema_registry.all()`, sorted by score descending.
  - `weights`: `(B, top_k)` float — softmax over the top_k selected scores.
  - `aux_loss`: scalar — load-balancing loss (Switch-style).
- `weights[i]` sums to 1.0 (within float tolerance).
- `selected_indices[i]` has `top_k` distinct entries.

### Invariants

**Reads only control.** `extract_control_state` pools only positions where
`normalize_kind(k) == "control"`. Perturbing content positions in `h` (with
control positions held fixed) does not change the output.

**Deterministic tie-breaking.** If two schemas have equal scores,
`torch.topk` selects the lower index.

**Selection is a function of control_state only.** `forward` accepts only
`control_state`. Given the same `control_state`, the output is identical.
Given different `control_state`, the output may differ.

**Full-pipeline claim (composed with Brick 3).** If `h = typed_attention(x,
kind, schema)`, and `x` and `x'` agree at control positions and differ at
content positions, then `extract_control_state(h, kind) ==
extract_control_state(h', kind)`. Consequently, `gate.forward` on both
yields identical selection.

## Non-functional
- O(B · N) time for the router; O(B · N) memory for scores.
- No filesystem or network.
- Thread-safe for eval-mode forward.
