"""Contract: encode/decode error behavior matches the declared error taxonomy."""
import pytest
from tokens import Token, TokenKind
from tests._helpers import sample_tokenizer, sample_tokens


def test_encode_raises_keyerror_on_unknown():
    tok = sample_tokenizer()
    unknown = Token(999, TokenKind.SPECIAL, "<unknown>")
    with pytest.raises(KeyError):
        tok.encode([unknown])


def test_encode_raises_on_first_unknown_position():
    """The KeyError message includes the position of the offending token."""
    tok = sample_tokenizer()
    tokens = sample_tokens()
    unknown = Token(999, TokenKind.SPECIAL, "<unknown>")
    seq = [tokens[1], tokens[4], unknown, tokens[2]]
    with pytest.raises(KeyError) as exc_info:
        tok.encode(seq)
    # Position 2 is mentioned in the message
    assert "2" in str(exc_info.value)


def test_decode_raises_keyerror_on_unknown_id():
    tok = sample_tokenizer()
    with pytest.raises(KeyError):
        tok.decode([999])


def test_encode_raises_on_metadata_mismatch():
    """A Token with a valid id but wrong metadata is rejected."""
    tok = sample_tokenizer()
    tampered = Token(10, TokenKind.CONTENT, "cat",
                     lang_id=0, content_id=999)  # content_id wrong
    with pytest.raises(KeyError):
        tok.encode([tampered])
