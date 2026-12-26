# tokens

Token, vocabulary, and tokenizer primitives for the typed-transformer experiment.

## Why this Brick exists

The typed-transformer claim (C0) is about language drift under a typed-attention firewall. To test that claim we need a data representation in which *language* and *content* are independently addressable — a token must know which language its surface form is in, and which semantic content it represents. This Brick defines exactly that representation and nothing else.

The Brick deliberately does not:

- tokenize natural language (the synthetic task uses a fixed small vocab);
- inject positional information (Brick 2);
- encode into tensors or perform any arithmetic (Brick 2 and onward).

## Public API

### `TokenKind`
Enum: `CONTENT`, `CONTROL`, `SPECIAL`.

### `Token(token_id, kind, surface, lang_id=None, content_id=None, control_lang=None)`
Immutable value. Raises `ValueError` on kind/metadata mismatch.

### `Vocab(tokens)`
Bijection between `token_id` and `Token`. Raises `ValueError` on duplicates or empty input.

Methods: `size()`, `lookup(id)`, `contains(t)`, `tokens()`.

### `Tokenizer(vocab)`
- `encode(seq: Sequence[Token]) -> list[int]`
- `decode(ids: Sequence[int]) -> list[Token]`
- `vocab` property

## Usage

```python
from tokens import Token, TokenKind, Vocab, Tokenizer

tokens = [
    Token(0, TokenKind.SPECIAL, "<pad>"),
    Token(1, TokenKind.SPECIAL, "<bos>"),
    Token(2, TokenKind.SPECIAL, "<eos>"),
    Token(10, TokenKind.CONTENT, "cat", lang_id=0, content_id=0),
    Token(20, TokenKind.CONTENT, "chat", lang_id=1, content_id=0),
    Token(30, TokenKind.CONTROL, "respond_en", control_lang=0),
    Token(31, TokenKind.CONTROL, "respond_fr", control_lang=1),
]
vocab = Vocab(tokens)
tok = Tokenizer(vocab)

seq = [tokens[1], tokens[3], tokens[5], tokens[2]]
ids = tok.encode(seq)            # [1, 10, 30, 2]
back = tok.decode(ids)           # [Token(1,...), Token(10,...), Token(30,...), Token(2,...)]
assert back == seq
```

Design rationale

Why Token carries both lang_id and content_id. The experiment needs to ask, of a generated output, "is this the right content, in the right language?" That requires the representation to expose those axes separately. Folding them into a single ID would make the claim unmeasurable.

Why control_lang is distinct from lang_id. A control token is not in a language — it specifies a language. Modeling it as a separate field prevents the control signal from being confused with content-language statistics at any downstream Brick.

Why Vocab is immutable. The "single reason to change" for Vocab is "the token set changes." A builder-pattern class would blur that. Rebuilding the Vocab is the honest way to change the token set, and it forces the change to be visible.

Why validation lives in Token.__post_init__. If a CONTENT token could carry a control_lang, the type system would silently allow category mistakes at the boundary between content and control — exactly the failure mode the experiment is trying to prevent. Fail fast, at construction.

Why no falsifiable claim. A Brick with a claim asserts something empirical. tokens asserts only structural properties (round-trip, injectivity, bijection), which are verified as invariants. Declaring an empirical claim here would dilute the claim space; C0 lives at the experiment Brick.

Running tests

From bricks/tokens/:

```bash
python -m pip install -e .    # build (optional; pytest can run without it)
python -m pytest tests/ -v
```

Conformance

· Seven artifacts: implementation, contract, tests (five categories), docs, manifest, build spec, lifecycle metadata.
· Eight required properties: P1–P8 satisfied. P9 (single reason to change) yes. P10 (executable docs) yes (README example is covered by a contract test).
· Linter: expected to pass. See FAILURES.md for methodology ambiguities encountered while writing this Brick.

