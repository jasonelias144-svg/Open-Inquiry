"""Contract: decode(encode(seq)) == seq for all valid sequences."""
import pytest
from tokens import Token
from tests._helpers import sample_tokenizer, sample_tokens


def test_roundtrip_special_only():
    tok = sample_tokenizer()
    seq = [t for t in sample_tokens() if t.kind.value == "special"]
    assert tok.decode(tok.encode(seq)) == seq


def test_roundtrip_content_only():
    tok = sample_tokenizer()
    seq = [t for t in sample_tokens() if t.kind.value == "content"]
    assert tok.decode(tok.encode(seq)) == seq


def test_roundtrip_control_only():
    tok = sample_tokenizer()
    seq = [t for t in sample_tokens() if t.kind.value == "control"]
    assert tok.decode(tok.encode(seq)) == seq


def test_roundtrip_mixed_all_kinds():
    tok = sample_tokenizer()
    tokens = sample_tokens()
    seq = [tokens[1], tokens[4], tokens[10], tokens[2]]  # bos cat respond_en eos
    assert tok.decode(tok.encode(seq)) == seq


def test_roundtrip_full_vocab():
    tok = sample_tokenizer()
    seq = sample_tokens()
    assert tok.decode(tok.encode(seq)) == seq


def test_roundtrip_with_repeated_tokens():
    tok = sample_tokenizer()
    tokens = sample_tokens()
    cat = tokens[4]
    seq = [cat, cat, cat, cat]
    assert tok.decode(tok.encode(seq)) == seq
