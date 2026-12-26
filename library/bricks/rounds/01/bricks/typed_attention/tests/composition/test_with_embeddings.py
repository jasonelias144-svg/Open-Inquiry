"""Composition: Brick 2 (embeddings) -> Brick 3 (typed_attention)."""
import torch
from embeddings import Embedding
from typed_attention import AttentionSchema, TypedAttention, TypedKind


def test_embedding_to_typed_attention_shape():
    emb = Embedding(vocab_size=32, d_model=16, max_len=16, padding_idx=0)
    attn = TypedAttention(d_model=16, n_heads=4)
    ids = torch.tensor([[1, 10, 30, 2]])         # (1, 4)
    x = emb(ids)                                  # (1, 4, 16)
    kind = [TypedKind.CONTENT, TypedKind.CONTENT,
            TypedKind.CONTROL, TypedKind.CONTENT]
    schema = AttentionSchema(
        name="content_sees_control", content_attends_control=True,
        causal=False)
    out = attn(x, kind, schema)
    assert out.shape == (1, 4, 16)


def test_composition_with_more_positions():
    emb = Embedding(vocab_size=32, d_model=16, max_len=16, padding_idx=0)
    attn = TypedAttention(d_model=16, n_heads=4)
    ids = torch.tensor([[1, 10, 11, 30, 2]])
    x = emb(ids)
    kind = [TypedKind.CONTENT, TypedKind.CONTENT, TypedKind.CONTENT,
            TypedKind.CONTROL, TypedKind.CONTENT]
    schema = AttentionSchema(
        name="t", content_attends_control=False, causal=False)
    out = attn(x, kind, schema)
    assert out.shape == (1, 5, 16)


def test_token_kind_from_brick1_normalizes():
    """Brick 1's TokenKind.CONTROL must normalize to 'control'."""
    from tokens import TokenKind
    from typed_attention import normalize_kind
    assert normalize_kind(TokenKind.CONTROL) == "control"
    assert normalize_kind(TokenKind.CONTENT) == "content"
    # SPECIAL is treated as content by convention
    assert normalize_kind(TokenKind.SPECIAL) == "content"
