# Contract: typed_attention

The firewall primitive. Typed attention with `CONTENT` and `CONTROL`
positions where control positions attend only to control positions.

## Structural contract

### Types
- `TypedKind` — enum: `CONTENT`, `CONTROL`.
- `Wiring` — enum: `CONTENT_STREAM`, `CONTROL_STREAM`, `BOTH`. Metadata.
- `AttentionSchema(name, content_attends_control, causal, wiring)` — frozen dataclass.
- `SchemaRegistry(schemas)` — immutable after construction.
- `TypedAttention(d_model, n_heads)` — nn.Module with `W_Q, W_K, W_V, W_O`.

### Errors
- `ValueError` if `d_model % n_heads != 0`.
- `ValueError` if `len(kind) != seq_len`.
- `ValueError` on empty schema name, or `content_attends_control` not bool.
- `ValueError` on duplicate schema name in registry.
- `KeyError` on lookup of unknown schema.

### Immutability
- `AttentionSchema` is frozen.
- `SchemaRegistry` exposes no mutators.
- `TypedAttention` parameters are mutated by training (standard).

## Behavioral contract

### Preconditions
- `x`: `(batch, seq_len, d_model)` float.
- `kind`: sequence of length `seq_len`; values are `"content"`, `"control"`,
  `TypedKind`, or any object with `.value` matching `"control"`.
- `schema`: an `AttentionSchema` instance.

### Postconditions
- Output shape `(batch, seq_len, d_model)`, dtype matching input.
- Output is deterministic in eval mode.
- Attention weights (when `return_weights=True`): `(batch, n_heads, seq_len, seq_len)`.
- Attention weights per query row sum to 1 (over masked-in positions).
- Attention weights at masked-out positions are exactly 0.

### Invariants

**Firewall.** For `i` with `normalize_kind(kind[i]) == "control"`, and any `j`,
`mask[i, j] == True` implies `normalize_kind(kind[j]) == "control"`.

**Self-attention always allowed.** `mask[i, i] == True` for all `i`.

**Causal flag.** If `schema.causal`, then `mask[i, j] == True` implies `j <= i`.

**Content→control permission.** For `i` with kind `"content"` and `j` with kind
`"control"`, `mask[i, j] == True` iff `schema.content_attends_control` (modulo
the causal flag).

**Content→content always allowed.** For `i, j` both kind `"content"`,
`mask[i, j] == True` (modulo causal).

### Ordering, concurrency, lifetime
- No required call ordering.
- Thread-safe for eval-mode forward.
- Stateless between calls.

## Non-functional
- O(B·H·T²·d_head) time and O(B·H·T²) memory for attention weights.
- Device-agnostic (CPU/CUDA).
- No filesystem or network.
