# Contract: embeddings

Represents token sequences as dense vectors by combining learned token
embeddings with positional encodings. The positional encoding is the
architectural substitute for recurrence (see transformer paper §3.5).

## Structural contract

### Public types
- `Embedding(vocab_size, d_model, max_len, padding_idx=None, positional="sinusoidal")`
  Combined token + positional embedding module.
- `TokenEmbedding(vocab_size, d_model, padding_idx=None)` — the token lookup table.
- `PositionalEncoding(d_model, max_len)` — sinusoidal, stateless.
- `LearnedPositionalEncoding(d_model, max_len)` — learned position table.

### Errors
- `ValueError` if `d_model % 2 != 0` (sinusoidal PE requires even dimension).
- `ValueError` on unknown `positional` mode.
- `ValueError` if forward input is not 2D or `seq_len > max_len`.

### Immutability
- Modules are standard `torch.nn.Module`: parameters are mutated by training.
- Positional encoding buffers are registered via `register_buffer`.

## Behavioral contract

### Preconditions
- Forward input `ids`: `torch.LongTensor` of shape `(batch, seq_len)`.
- `seq_len <= max_len`.
- `ids` values in `[0, vocab_size)`.

### Postconditions
- Output is `torch.FloatTensor` of shape `(batch, seq_len, d_model)`.
- Output dtype is float32.
- Deterministic: same input → same output (in eval mode).
- Batch independence: processing `[a, b]` gives the same per-sample results as processing `[a]` and `[b]` separately (in eval mode).
- Padding: if `padding_idx` is set, the token embedding for `ids == padding_idx` is the zero vector; the position encoding still applies (padding is masked by attention, not by embedding).

### Invariants
- For any `p in [0, max_len)`, PE(p) is the sinusoidal vector:
  `PE(p, 2i) = sin(p / 10000^(2i/d_model))`, `PE(p, 2i+1) = cos(p / 10000^(2i/d_model))`.
- Sinusoidal PE is injective: `PE(p) != PE(q)` for `p != q`.

## Non-functional
- No filesystem, network, or side effects.
- Thread-safe for eval-mode forward passes.
- Compatible with CPU and (if available) CUDA.
