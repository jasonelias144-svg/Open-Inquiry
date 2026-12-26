import torch
import pytest
from control_gate import extract_control_state
from typed_attention import TypedKind


def test_basic():
    h = torch.randn(2, 4, 8)
    kind = [TypedKind.CONTENT, TypedKind.CONTROL,
            TypedKind.CONTENT, TypedKind.CONTROL]
    cs = extract_control_state(h, kind)
    assert cs.shape == (2, 8)
    # Should equal mean of positions 1 and 3
    expected = (h[:, 1, :] + h[:, 3, :]) / 2
    assert torch.allclose(cs, expected, atol=1e-6)


def test_single_control_position():
    h = torch.randn(1, 3, 8)
    kind = [TypedKind.CONTENT, TypedKind.CONTROL, TypedKind.CONTENT]
    cs = extract_control_state(h, kind)
    assert torch.allclose(cs, h[:, 1, :], atol=1e-6)


def test_no_control_positions_raises():
    h = torch.randn(1, 4, 8)
    kind = [TypedKind.CONTENT] * 4
    with pytest.raises(ValueError):
        extract_control_state(h, kind)


def test_wrong_h_dim_raises():
    h = torch.randn(4, 8)
    kind = [TypedKind.CONTROL] * 4
    with pytest.raises(ValueError):
        extract_control_state(h, kind)


def test_kind_length_mismatch_raises():
    h = torch.randn(1, 4, 8)
    kind = [TypedKind.CONTROL] * 3
    with pytest.raises(ValueError):
        extract_control_state(h, kind)


def test_accepts_string_and_token_kind():
    """Accepts strings and TokenKind from Brick 1 (both normalizable)."""
    h = torch.randn(1, 3, 8)
    cs = extract_control_state(h, ["content", "control", "content"])
    assert torch.allclose(cs, h[:, 1, :], atol=1e-6)

    from tokens import TokenKind
    cs2 = extract_control_state(
        h, [TokenKind.CONTENT, TokenKind.CONTROL, TokenKind.CONTENT])
    assert torch.allclose(cs, cs2, atol=1e-6)
