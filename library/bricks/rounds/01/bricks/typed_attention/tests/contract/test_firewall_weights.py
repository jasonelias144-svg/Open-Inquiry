"""Contract: masked-out edges have exactly zero attention weight."""
import torch
from typed_attention import AttentionSchema, TypedKind
from tests._helpers import small_attention


def _schema(cac=True, causal=False):
    return AttentionSchema(
        name="t", content_attends_control=cac, causal=causal)


def test_control_to_content_weight_is_zero():
    """The firewall, at the weight level."""
    attn = small_attention()
    # kind: [content, content, control, content, control, content]
    kind = [TypedKind.CONTENT, TypedKind.CONTENT, TypedKind.CONTROL,
            TypedKind.CONTENT, TypedKind.CONTROL, TypedKind.CONTENT]
    x = torch.randn(1, 6, 16)
    _, weights = attn(x, kind, _schema(), return_weights=True)
    # Control positions are 2, 4. Content positions are 0, 1, 3, 5.
    # Weights from control rows to content columns must be zero.
    control_rows = [2, 4]
    content_cols = [0, 1, 3, 5]
    for q in control_rows:
        for k in content_cols:
            assert weights[0, :, q, k].abs().max().item() < 1e-6, (
                f"weight from control {q} to content {k} is not zero")


def test_content_to_control_weight_is_zero_when_disallowed():
    attn = small_attention()
    kind = [TypedKind.CONTENT, TypedKind.CONTROL, TypedKind.CONTENT]
    x = torch.randn(1, 3, 16)
    _, weights = attn(
        x, kind, _schema(cac=False), return_weights=True)
    # Content positions 0, 2 cannot attend to control position 1.
    for q in [0, 2]:
        assert weights[0, :, q, 1].abs().max().item() < 1e-6


def test_content_to_control_weight_is_nonzero_when_allowed():
    attn = small_attention()
    kind = [TypedKind.CONTENT, TypedKind.CONTROL, TypedKind.CONTENT]
    x = torch.randn(1, 3, 16)
    _, weights = attn(
        x, kind, _schema(cac=True), return_weights=True)
    # Content position 0 attends to control at 1 (permitted; likely nonzero).
    w = weights[0, :, 0, 1]
    assert w.max().item() > 0, "no weight from content to control when allowed"


def test_causal_blocks_future_edges():
    attn = small_attention()
    kind = [TypedKind.CONTENT] * 4
    x = torch.randn(1, 4, 16)
    _, weights = attn(
        x, kind, _schema(cac=True, causal=True), return_weights=True)
    for q in range(4):
        for k in range(q + 1, 4):
            assert weights[0, :, q, k].abs().max().item() < 1e-6, (
                f"causal failed: q={q}, k={k}")
