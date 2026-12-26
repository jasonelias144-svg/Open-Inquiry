# embeddings

Token + positional embedding layer for the typed-transformer experiment.

## Why this Brick exists

The transformer has no recurrence, so order must be injected. This Brick owns
that injection, and it declares a falsifiable claim about the injection: that
sinusoidal positional encoding is injective. If two positions encoded to the
same vector, the architecture could not distinguish them, and the "typed"
experiment would lose a core property.

This Brick deliberately does **not** own:
- attention or masking (Brick 3)
- tokenization (Brick 1)
- training the embedding table (experiment Brick 5)

## Public API

### `Embedding(vocab_size, d_model, max_len, padding_idx=None, positional="sinusoidal")`
Main class. `forward(ids)` → `(batch, seq_len, d_model)` float32.

### `TokenEmbedding(vocab_size, d_model, padding_idx=None)`
Token lookup table.

### `PositionalEncoding(d_model, max_len)`
Sinusoidal position encoding. `forward(seq_len)` → `(seq_len, d_model)`.

### `LearnedPositionalEncoding(d_model, max_len)`
Learned position table (nn.Embedding over positions).

## Usage

```python
import torch
from embeddings import Embedding

emb = Embedding(vocab_size=32, d_model=64, max_len=16, padding_idx=0)
ids = torch.tensor([[1, 5, 7, 2], [1, 5, 8, 2]])  # (2, 4)
out = emb(ids)
assert out.shape == (2, 4, 64)
```

Composition with Brick 1

```python
from tokens import Tokenizer, Vocab
from embeddings import Embedding

tok = Tokenizer(vocab)
ids_list = tok.encode(seq)                # list[int]
ids = torch.tensor([ids_list])            # (1, n) LongTensor
out = emb(ids)                            # (1, n, d_model)
```

Design rationale

Why even d_model? Sinusoidal PE uses paired sin/cos terms at each
frequency. Odd d_model would require either an unpaired sin (ambiguous) or
a padding dimension (wasteful). Rejecting odd is honest.

Why is the claim about sinusoidal and not learned? Sinusoidal's injectivity
is a mathematical fact that can be verified at construction. Learned PE's
injectivity is only guaranteed at initialization and can collapse during
training. Stating the claim only for sinusoidal makes it testable without
training.

Why expose TokenEmbedding separately? It's the unit that Brick 5's
experiment will train. Keeping it public means the experiment can inspect
parameters directly.

Why not scale by sqrt(d_model)? The paper does this (§3.4), but it's a
training trick with no architectural meaning for a small experiment. Adding
it as an option would be cleaner than baking it in.

Running tests

```bash
python -m pytest tests/ -v
```

Conformance

· 7 artifacts, 8 required properties: all satisfied.
· Falsifiable claim present and tested (tests/claims/test_positional_injectivity.py).
· Composition test is real: composes with Brick 1 (tests/composition/).

