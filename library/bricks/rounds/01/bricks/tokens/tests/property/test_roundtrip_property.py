"""Property: decode(encode(seq)) == seq for randomly generated sequences.

Simple property test using Python's `random` with a fixed seed. No external
property-testing library is required; the invariant is checked over many
generated sequences.
"""
import random

from tokens import Token, TokenKind
from tests._helpers import sample_tokenizer, sample_tokens


def _random_sequence(rng: random.Random, vocab_tokens: list[Token],
                     max_len: int = 20) -> list[Token]:
    length = rng.randint(0, max_len)
    return [rng.choice(vocab_tokens) for _ in range(length)]


def test_roundtrip_over_random_sequences():
    tok = sample_tokenizer()
    tokens = sample_tokens()
    rng = random.Random(20240101)
    for _ in range(500):
        seq = _random_sequence(rng, tokens)
        assert tok.decode(tok.encode(seq)) == seq


def test_roundtrip_length_preserved():
    tok = sample_tokenizer()
    tokens = sample_tokens()
    rng = random.Random(20240102)
    for _ in range(200):
        seq = _random_sequence(rng, tokens)
        ids = tok.encode(seq)
        assert len(ids) == len(seq)


def test_roundtrip_ids_in_range():
    tok = sample_tokenizer()
    tokens = sample_tokens()
    vocab_size = tok.vocab.size()
    rng = random.Random(20240103)
    for _ in range(200):
        seq = _random_sequence(rng, tokens)
        ids = tok.encode(seq)
        assert all(0 <= i < vocab_size for i in ids)
