import pytest
from tokens import Token, TokenKind, Vocab
from tests._helpers import sample_tokens, sample_vocab


def test_vocab_size():
    v = sample_vocab()
    assert v.size() == len(sample_tokens())


def test_vocab_lookup_roundtrip():
    v = sample_vocab()
    for t in v.tokens():
        assert v.lookup(t.token_id) == t


def test_vocab_contains_true_for_registered():
    v = sample_vocab()
    for t in v.tokens():
        assert v.contains(t)


def test_vocab_contains_false_for_unregistered_id():
    v = sample_vocab()
    unknown = Token(999, TokenKind.SPECIAL, "<unknown>")
    assert not v.contains(unknown)


def test_vocab_contains_false_for_metadata_mismatch():
    """A Token with a valid id but different metadata is not in the vocab."""
    v = sample_vocab()
    tampered = Token(10, TokenKind.CONTENT, "cat",
                     lang_id=0, content_id=999)  # content_id wrong
    assert not v.contains(tampered)


def test_vocab_duplicate_id_raises():
    tokens = [
        Token(0, TokenKind.SPECIAL, "<pad>"),
        Token(0, TokenKind.SPECIAL, "<bos>"),
    ]
    with pytest.raises(ValueError):
        Vocab(tokens)


def test_vocab_empty_raises():
    with pytest.raises(ValueError):
        Vocab([])


def test_vocab_non_token_raises():
    with pytest.raises(TypeError):
        Vocab(["not a token"])


def test_vocab_lookup_unknown_raises():
    v = sample_vocab()
    with pytest.raises(KeyError):
        v.lookup(999)


def test_vocab_tokens_sorted_by_id():
    v = sample_vocab()
    ids = [t.token_id for t in v.tokens()]
    assert ids == sorted(ids)
