import pytest
from tokens import Token, TokenKind, Tokenizer
from tests._helpers import sample_tokenizer, sample_tokens


def test_encode_basic():
    tok = sample_tokenizer()
    tokens = sample_tokens()
    seq = [tokens[1], tokens[4], tokens[10], tokens[2]]  # bos, cat, respond_en, eos
    assert tok.encode(seq) == [1, 10, 30, 2]


def test_decode_basic():
    tok = sample_tokenizer()
    tokens = sample_tokens()
    seq = tok.decode([1, 10, 30, 2])
    assert [t.token_id for t in seq] == [1, 10, 30, 2]
    assert seq[0].surface == "<bos>"
    assert seq[1].surface == "cat"
    assert seq[2].surface == "respond_en"
    assert seq[3].surface == "<eos>"


def test_encode_unknown_token_raises():
    tok = sample_tokenizer()
    unknown = Token(999, TokenKind.SPECIAL, "<unknown>")
    with pytest.raises(KeyError):
        tok.encode([unknown])


def test_decode_unknown_id_raises():
    tok = sample_tokenizer()
    with pytest.raises(KeyError):
        tok.decode([999])


def test_encode_empty_sequence():
    tok = sample_tokenizer()
    assert tok.encode([]) == []


def test_decode_empty_sequence():
    tok = sample_tokenizer()
    assert tok.decode([]) == []


def test_tokenizer_vocab_property():
    tok = sample_tokenizer()
    assert tok.vocab is tok.vocab  # same instance
    assert tok.vocab.size() == len(sample_tokens())
