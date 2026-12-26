import pytest
from tokens import Token, TokenKind


def test_special_token_valid():
    t = Token(0, TokenKind.SPECIAL, "<pad>")
    assert t.token_id == 0
    assert t.kind is TokenKind.SPECIAL
    assert t.lang_id is None
    assert t.content_id is None
    assert t.control_lang is None


def test_content_token_valid():
    t = Token(10, TokenKind.CONTENT, "cat", lang_id=0, content_id=0)
    assert t.lang_id == 0
    assert t.content_id == 0


def test_control_token_valid():
    t = Token(30, TokenKind.CONTROL, "respond_en", control_lang=0)
    assert t.control_lang == 0


def test_content_requires_lang_and_content():
    with pytest.raises(ValueError):
        Token(10, TokenKind.CONTENT, "cat", lang_id=0)  # missing content_id
    with pytest.raises(ValueError):
        Token(10, TokenKind.CONTENT, "cat", content_id=0)  # missing lang_id


def test_content_cannot_have_control_lang():
    with pytest.raises(ValueError):
        Token(10, TokenKind.CONTENT, "cat",
              lang_id=0, content_id=0, control_lang=0)


def test_control_requires_control_lang():
    with pytest.raises(ValueError):
        Token(30, TokenKind.CONTROL, "respond_en")


def test_control_cannot_have_lang_or_content():
    with pytest.raises(ValueError):
        Token(30, TokenKind.CONTROL, "respond_en",
              control_lang=0, lang_id=0)
    with pytest.raises(ValueError):
        Token(30, TokenKind.CONTROL, "respond_en",
              control_lang=0, content_id=0)


def test_special_cannot_have_any_language_metadata():
    with pytest.raises(ValueError):
        Token(0, TokenKind.SPECIAL, "<pad>", lang_id=0)
    with pytest.raises(ValueError):
        Token(0, TokenKind.SPECIAL, "<pad>", content_id=0)
    with pytest.raises(ValueError):
        Token(0, TokenKind.SPECIAL, "<pad>", control_lang=0)


def test_negative_token_id_raises():
    with pytest.raises(ValueError):
        Token(-1, TokenKind.SPECIAL, "<pad>")


def test_empty_surface_raises():
    with pytest.raises(ValueError):
        Token(0, TokenKind.SPECIAL, "")


def test_token_is_hashable():
    t = Token(10, TokenKind.CONTENT, "cat", lang_id=0, content_id=0)
    # Frozen dataclass: hashable and usable as dict key / set member.
    assert hash(t) is not None
    assert {t} == {t}


def test_token_equality():
    t1 = Token(10, TokenKind.CONTENT, "cat", lang_id=0, content_id=0)
    t2 = Token(10, TokenKind.CONTENT, "cat", lang_id=0, content_id=0)
    t3 = Token(10, TokenKind.CONTENT, "cat", lang_id=1, content_id=0)
    assert t1 == t2
    assert t1 != t3
