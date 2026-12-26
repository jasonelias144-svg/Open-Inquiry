"""Shared test fixtures. Not a test module itself.

Builds a small representative vocab that the other tests reuse.
"""
from tokens import Token, TokenKind, Vocab, Tokenizer


def sample_tokens() -> list[Token]:
    """A small vocab covering all three kinds and both languages.

    IDs are assigned so that SPECIAL tokens occupy 0..3, CONTENT in lang 0
    starts at 10, CONTENT in lang 1 starts at 20, CONTROL at 30.
    """
    return [
        # SPECIAL
        Token(0, TokenKind.SPECIAL, "<pad>"),
        Token(1, TokenKind.SPECIAL, "<bos>"),
        Token(2, TokenKind.SPECIAL, "<eos>"),
        Token(3, TokenKind.SPECIAL, "<sep>"),
        # CONTENT in lang 0
        Token(10, TokenKind.CONTENT, "cat", lang_id=0, content_id=0),
        Token(11, TokenKind.CONTENT, "dog", lang_id=0, content_id=1),
        Token(12, TokenKind.CONTENT, "bird", lang_id=0, content_id=2),
        # CONTENT in lang 1 (same content_ids, different surfaces)
        Token(20, TokenKind.CONTENT, "chat", lang_id=1, content_id=0),
        Token(21, TokenKind.CONTENT, "chien", lang_id=1, content_id=1),
        Token(22, TokenKind.CONTENT, "oiseau", lang_id=1, content_id=2),
        # CONTROL
        Token(30, TokenKind.CONTROL, "respond_en", control_lang=0),
        Token(31, TokenKind.CONTROL, "respond_fr", control_lang=1),
    ]


def sample_vocab() -> Vocab:
    return Vocab(sample_tokens())


def sample_tokenizer() -> Tokenizer:
    return Tokenizer(sample_vocab())
