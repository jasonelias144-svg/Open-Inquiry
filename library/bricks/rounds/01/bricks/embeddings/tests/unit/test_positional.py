import math
import torch
import pytest
from embeddings import PositionalEncoding, LearnedPositionalEncoding


def test_sinusoidal_shape():
    pe = PositionalEncoding(d_model=8, max_len=16)
    out = pe(4)
    assert out.shape == (4, 8)


def test_sinusoidal_first_position():
    """PE(0) should be [0, 1, 0, 1, ...] (sin(0)=0, cos(0)=1)."""
    pe = PositionalEncoding(d_model=8, max_len=4)
    out = pe(1)
    expected = torch.tensor([0.0, 1.0, 0.0, 1.0, 0.0, 1.0, 0.0, 1.0])
    assert torch.allclose(out[0], expected, atol=1e-6)


def test_sinusoidal_formula_correctness():
    """Verify against manual computation for position 3."""
    d_model = 8
    pe = PositionalEncoding(d_model=d_model, max_len=10)
    pos = 3
    out = pe(4)[pos]
    expected = []
    for i in range(d_model // 2):
        freq = 1.0 / (10000 ** (2 * i / d_model))
        expected.append(math.sin(pos * freq))
        expected.append(math.cos(pos * freq))
    assert torch.allclose(out, torch.tensor(expected), atol=1e-6)


def test_sinusoidal_registered_as_buffer():
    pe = PositionalEncoding(d_model=8, max_len=10)
    assert "pe" in dict(pe.named_buffers())


def test_learned_shape():
    pe = LearnedPositionalEncoding(d_model=8, max_len=10)
    out = pe(4)
    assert out.shape == (4, 8)


def test_learned_is_trainable():
    pe = LearnedPositionalEncoding(d_model=8, max_len=10)
    params = list(pe.parameters())
    assert len(params) == 1  # one nn.Embedding weight
    assert params[0].requires_grad


def test_sinusoidal_buffer_does_not_require_grad():
    pe = PositionalEncoding(d_model=8, max_len=10)
    assert not pe.pe.requires_grad
