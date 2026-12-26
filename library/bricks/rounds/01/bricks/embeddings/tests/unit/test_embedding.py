import torch
import pytest
from embeddings import Embedding
from tests._helpers import small_embedding


def test_forward_output_shape():
    emb = small_embedding()
    ids = torch.tensor([[1, 2, 3, 4], [5, 6, 7, 8]])
    out = emb(ids)
    assert out.shape == (2, 4, 8)


def test_forward_output_dtype():
    emb = small_embedding()
    ids = torch.tensor([[1, 2, 3]])
    out = emb(ids)
    assert out.dtype == torch.float32


def test_forward_deterministic():
    emb = small_embedding()
    emb.eval()
    ids = torch.tensor([[1, 2, 3]])
    out1 = emb(ids)
    out2 = emb(ids)
    assert torch.equal(out1, out2)


def test_forward_single_token():
    emb = small_embedding()
    ids = torch.tensor([[5]])
    out = emb(ids)
    assert out.shape == (1, 1, 8)


def test_forward_rejects_3d_input():
    emb = small_embedding()
    ids = torch.zeros(2, 3, 4, dtype=torch.long)
    with pytest.raises(ValueError):
        emb(ids)


def test_forward_rejects_seq_too_long():
    emb = small_embedding()  # max_len=12
    ids = torch.zeros(1, 20, dtype=torch.long)
    with pytest.raises(ValueError):
        emb(ids)


def test_odd_d_model_raises():
    with pytest.raises(ValueError):
        Embedding(vocab_size=16, d_model=7, max_len=10)


def test_unknown_positional_raises():
    with pytest.raises(ValueError):
        Embedding(vocab_size=16, d_model=8, max_len=10,
                  positional="rope")


def test_gradient_flows_through_output():
    emb = small_embedding()
    ids = torch.tensor([[1, 2, 3]])
    out = emb(ids)
    out.sum().backward()
    # Token embedding gradient should exist and be finite
    assert emb.token.embed.weight.grad is not None
    assert torch.isfinite(emb.token.embed.weight.grad).all()


def test_padding_idx_zero_embedding():
    emb = small_embedding()  # padding_idx=0
    ids = torch.tensor([[0, 1, 2, 3]])
    out = emb(ids)
    # Position 0 (padding) should have zero token embedding
    # But position encoding still applies
    pos = emb.pos(4)  # (4, 8)
    # out[0, 0] should equal pos[0] (token emb for padding is 0)
    assert torch.allclose(out[0, 0], pos[0], atol=1e-6)
