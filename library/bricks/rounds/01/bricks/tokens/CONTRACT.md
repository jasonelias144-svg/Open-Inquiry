# Contract: tokens

This Brick is the frontend representation layer for the typed-transformer
experiment. It owns the definition of a Token (its kind and language/content
metadata) and the bijection between Tokens and integer IDs. Nothing else.

## Structural contract

### Types

- `TokenKind` — enum with exactly three members: `CONTENT`, `CONTROL`, `SPECIAL`.
- `Token` — immutable value type (frozen dataclass) with fields:
  - `token_id: int` — the vocab index; unique within a Vocab.
  - `kind: TokenKind`
  - `surface: str` — human-readable surface form (for debugging and decode verification).
  - `lang_id: int | None` — for CONTENT: which language the surface is in (0/1 by experiment convention). None otherwise.
  - `content_id: int | None` — for CONTENT: semantic content index. None otherwise.
  - `control_lang: int | None` — for CONTROL: target output language. None otherwise.
- `Vocab` — immutable after construction; built from a sequence of Tokens.
- `Tokenizer` — wraps a Vocab and provides encode/decode.

### Errors

- `Token.__post_init__` raises `ValueError` on kind/metadata inconsistency.
- `Vocab.__init__` raises `ValueError` on duplicate `token_id` or empty input.
- `Vocab.lookup(id)` raises `KeyError` on unknown id.
- `Tokenizer.encode(seq)` raises `KeyError` on any Token not present in the Vocab.
- `Tokenizer.decode(ids)` raises `KeyError` on any unknown id.

### Immutability and aliasing

- `Token` is frozen (immutable and hashable).
- `Vocab` exposes no mutators. A new Vocab is required to change the token set.
- `Tokenizer` is stateless except for the Vocab reference.
- `encode` returns a fresh `list[int]`; the caller owns it.

## Behavioral contract

### Preconditions

- `Vocab(tokens)` — all `tokens` are `Token` instances with distinct `token_id`.
- `Tokenizer.encode(seq)` — every element of `seq` is a `Token`.
- `Tokenizer.decode(ids)` — every element of `ids` is an `int`.

### Postconditions

- `Tokenizer.encode(seq)` returns a `list[int]` of length `len(seq)`, each in `[0, vocab.size())`.
- `Tokenizer.decode(ids)` returns a `list[Token]` of length `len(ids)`.
- `decode(encode(seq)) == seq` for any sequence of Tokens in the Vocab.
- `encode(decode(ids)) == list(ids)` for any list of valid IDs.
- `Vocab.size() == len(vocab.tokens())`.
- `Vocab.contains(t)` iff `t.token_id in vocab` and `vocab.lookup(t.token_id) == t`.

### Invariants

- Bijection: `token_id <-> Token` is one-to-one and onto within a Vocab.
- Injective encode: if `encode(s1) == encode(s2)` then `s1 == s2`.
- Metadata-kind consistency: a Token's optional fields are populated iff required by its kind (validated at construction).

### Ordering, concurrency, lifetime

- No required call ordering. All public methods are pure.
- Thread-safe: no shared mutable state after construction.
- Lifetime: Vocab and Tokenizer are created once per experiment; no cleanup needed.

## Non-functional contract

- Latency: `encode`/`decode` scale linearly in sequence length; under 5ms for 1000-token sequences.
- Memory: `Vocab` is `O(vocab_size)`. A Tokenizer adds no per-call allocation beyond the output list.
- Permissions: none (pure Python, no filesystem/network).
- Observability: no logging or metrics; caller instruments as needed.
- Failure modes: all errors are deterministic (KeyError / ValueError); no partial writes.

## Out of scope

- Subword tokenization (BPE, WordPiece, SentencePiece).
- Character-level encoding.
- Language ID detection.
- Any tensor or numerical operation. The output `list[int]` is a pure-Python type; downstream Bricks decide how to consume it.
