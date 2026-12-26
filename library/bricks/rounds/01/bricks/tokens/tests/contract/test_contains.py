"""Contract: Vocab.contains(t) iff t is registered (full equality)."""
from tokens import Token, TokenKind
from tests._helpers import sample_vocab, sample_tokens


def test_contains_true_for_every_registered_token():
    v = sample_vocab()
    for t in sample_tokens():
        assert v.contains(t)


def test_contains_false_for_unregistered_id():
    v = sample_vocab()
    assert not v.contains(Token(999, TokenKind.SPECIAL, "<unknown>"))


def test_contains_false_for_metadata_mismatch():
    v = sample_vocab()
    # Same id as a registered content token, different content_id
    tampered = Token(10, TokenKind.CONTENT, "cat",
                     lang_id=0, content_id=999)
    assert not v.contains(tampered)


def test_contains_false_for_kind_mismatch():
    v = sample_vocab()
    # Same id as a registered content token, but as a SPECIAL token
    tampered = Token(10, TokenKind.SPECIAL, "cat")
    assert not v.contains(tampered)


def test_contains_false_for_surface_mismatch():
    v = sample_vocab()
    # Same id, same kind, same lang, same content — different surface
    tampered = Token(10, TokenKind.CONTENT, "CAT",  # wrong surface
                     lang_id=0, content_id=0)
    assert not v.contains(tampered)
