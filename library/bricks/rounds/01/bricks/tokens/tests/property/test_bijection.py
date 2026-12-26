"""Property: encode is injective; Vocab is bijective."""
import random

from tokens import Token, TokenKind
from tests._helpers import sample_tokenizer, sample_vocab, sample_tokens


def test_encode_injective_over_random_sequences():
    """If encode(s1) == encode(s2), then s1 == s2."""
    tok = sample_tokenizer()
    tokens = sample_tokens()
    rng = random.Random(20240104)
    # Generate many pairs of short sequences and check injectivity
    for _ in range(200):
        n = rng.randint(0, 5)
        s1 = [rng.choice(tokens) for _ in range(n)]
        s2 = [rng.choice(tokens) for _ in range(n)]
        if tok.encode(s1) == tok.encode(s2):
            assert s1 == s2


def test_vocab_bijection_by_id():
    """Every token_id in the vocab has exactly one Token, and vice versa."""
    v = sample_vocab()
    seen_ids: set[int] = set()
    for t in v.tokens():
        assert t.token_id not in seen_ids
        seen_ids.add(t.token_id)
        assert v.lookup(t.token_id) == t


def test_decode_encode_identity_on_all_ids():
    """For every id in the vocab, decode -> encode is identity."""
    tok = sample_tokenizer()
    for t in sample_tokens():
        ids = tok.encode([t])
        assert ids == [t.token_id]
        assert tok.decode(ids) == [t]


def test_lookup_then_contains():
    v = sample_vocab()
    for t in sample_tokens():
        looked = v.lookup(t.token_id)
        assert v.contains(looked)
