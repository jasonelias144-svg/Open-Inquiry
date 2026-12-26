"""Composition test: Brick 1 (tokens) -> Brick 2 (embeddings).

This is the real composition test. It uses the actual Tokenizer from Brick 1
and feeds its output into the Embedding from Brick 2.
"""
import torch

from tokens import Token, TokenKind, Vocab, Tokenizer
from embeddings import Embedding


def _small_vocab() -> Vocab:
    return Vocab([
        Token(0, TokenKind.SPECIAL, "<pad>"),
        Token(1, TokenKind.SPECIAL, "<bos>"),
        Token(2, TokenKind.SPECIAL, "<eos>"),
        Token(10, TokenKind.CONTENT, "cat", lang_id=0, content_id=0),
        Token(11, TokenKind.CONTENT, "dog", lang_id=0, content_id=1),
        Token(20, TokenKind.CONTENT, "chat", lang_id=1, content_id=0),
        Token(21, TokenKind.CONTENT, "chien", lang_id=1, content_id=1),
        Token(30, TokenKind.CONTROL, "respond_en", control_lang=0),
        Token(31, TokenKind.CONTROL, "respond_fr", control_lang=1),
    ])


def test_tokenizer_encode_to_embedding():
    """The full pipeline: Token sequence -> ids -> embedding tensor."""
    vocab = _small_vocab()
    tok = Tokenizer(vocab)
    emb = Embedding(vocab_size=vocab.size(), d_model=8, max_len=10,
                    padding_idx=0)

    # Build a token sequence
    bos = vocab.lookup(1)
    cat = vocab.lookup(10)
    ctrl_en = vocab.lookup(30)
    eos = vocab.lookup(2)
    seq = [bos, cat, ctrl_en, eos]

    # Brick 1: encode
    ids_list = tok.encode(seq)
    assert ids_list == [1, 10, 30, 2]

    # Brick 2: embed
    ids_tensor = torch.tensor([ids_list])
    out = emb(ids_tensor)
    assert out.shape == (1, 4, 8)


def test_composition_preserves_control_metadata():
    """The control token's control_lang is preserved through encode -> decode,
    and the embedding layer accepts the resulting ids."""
    vocab = _small_vocab()
    tok = Tokenizer(vocab)
    emb = Embedding(vocab_size=vocab.size(), d_model=8, max_len=10,
                    padding_idx=0)

    seq = [vocab.lookup(1), vocab.lookup(10), vocab.lookup(30), vocab.lookup(2)]
    ids = tok.encode(seq)
    decoded = tok.decode(ids)
    assert decoded[2].control_lang == 0
    assert decoded[2].kind is TokenKind.CONTROL

    out = emb(torch.tensor([ids]))
    assert out.shape == (1, 4, 8)


def test_composition_with_padding():
    """Sequences of different lengths padded to common length."""
    vocab = _small_vocab()
    tok = Tokenizer(vocab)
    emb = Embedding(vocab_size=vocab.size(), d_model=8, max_len=10,
                    padding_idx=0)
    emb.eval()

    seq1 = [vocab.lookup(1), vocab.lookup(10), vocab.lookup(2)]
    seq2 = [vocab.lookup(1), vocab.lookup(20), vocab.lookup(21), vocab.lookup(2)]
    ids1 = tok.encode(seq1) + [0]           # pad to 4
    ids2 = tok.encode(seq2)
    batch = torch.tensor([ids1, ids2])      # (2, 4)
    out = emb(batch)
    assert out.shape == (2, 4, 8)
    # Non-padding positions of seq1 match unpadded embedding
    unpadded = emb(torch.tensor([tok.encode(seq1)]))
    assert torch.allclose(out[0, :3], unpadded[0], atol=1e-6)
