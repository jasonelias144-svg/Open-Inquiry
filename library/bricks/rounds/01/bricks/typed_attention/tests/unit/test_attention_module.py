import torch
import pytest
from typed_attention import AttentionSchema, TypedAttention, TypedKind
from tests._helpers import sample_kind, small_attention


def _schema():
    return AttentionSchema(
        name="test", content_attends_control=True, causal=False)


def test_forward_shape():
    attn = small_attention()
    x = torch.randn(2, 6, 16)
    out = attn(x, sample_kind(), _schema())
    assert out.shape == (2, 6, 16)


def test_forward_dtype_matches_input():
    attn = small_attention()
    x = torch.randn(1, 6, 16, dtype=torch.float32)
    out = attn(x, sample_kind(), _schema())
    assert out.dtype == x.dtype


def test_forward_rejects_2d_input():
    attn = small_attention()
    x = torch.randn(6, 16)
    with pytest.raises(ValueError):
        attn(x, sample_kind(), _schema())


def test_forward_rejects_kind_length_mismatch():
    attn = small_attention()
    x = torch.randn(1, 6, 16)
    with pytest.raises(ValueError):
        attn(x, [TypedKind.CONTENT] * 5, _schema())


def test_forward_returns_weights_when_asked():
    attn = small_attention()
    x = torch.randn(1, 6, 16)
    out, weights = attn(x, sample_kind(), _schema(), return_weights=True)
    assert out.shape == (1, 6, 16)
    assert weights.shape == (1, 4, 6, 6)   # (B, H, T, T)


def test_attn_weights_sum_to_one_per_row():
    attn = small_attention()
    x = torch.randn(1, 6, 16)
    _, weights = attn(x, sample_kind(), _schema(), return_weights=True)
    row_sums = weights.sum(dim=-1)
    assert torch.allclose(row_sums, torch.ones_like(row_sums), atol=1e-5)


def test_d_model_not_divisible_by_heads_raises():
    with pytest.raises(ValueError):
        TypedAttention(d_model=15, n_heads=4)


def test_gradient_flows_through_all_projections():
    attn = small_attention()
    x = torch.randn(1, 6, 16)
    out = attn(x, sample_kind(), _schema())
    out.sum().backward()
    for name, param in attn.named_parameters():
        assert param.grad is not None, f"no grad for {name}"
        assert torch.isfinite(param.grad).all(), f"non-finite grad for {name}"
