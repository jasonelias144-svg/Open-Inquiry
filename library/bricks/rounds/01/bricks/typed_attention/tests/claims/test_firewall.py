"""Claim test: CONTROL-typed output is invariant to content perturbation
when control tokens are held fixed.

This is the falsifiable claim declared in brick.yaml. If the firewall were
broken (e.g., control positions were allowed to attend to content positions),
this test would fail.
"""
import torch
from typed_attention import AttentionSchema, TypedAttention, TypedKind
from tests._helpers import small_attention


def _schema(cac=True, causal=False):
    return AttentionSchema(
        name="claim", content_attends_control=cac, causal=causal)


def _random_kind(n: int, control_indices: list[int]) -> list[TypedKind]:
    return [TypedKind.CONTROL if i in control_indices else TypedKind.CONTENT
            for i in range(n)]


def _run_with_firewall_claim(control_indices, seq_len, d_model=16):
    """Build x, x' that agree at control indices and differ at content.
    Run both through TypedAttention. Return (y, y', kind)."""
    attn = small_attention()
    attn.eval()
    kind = _random_kind(seq_len, control_indices)

    x = torch.randn(1, seq_len, d_model)
    x_perturbed = x.clone()
    content_indices = [i for i in range(seq_len) if i not in control_indices]
    for i in content_indices:
        x_perturbed[0, i] = torch.randn(d_model)

    schema = _schema()
    y = attn(x, kind, schema)
    y_perturbed = attn(x_perturbed, kind, schema)
    return y, y_perturbed, kind


def test_control_output_invariant_to_content_perturbation_basic():
    control_indices = [2, 4]
    y, y_perturbed, kind = _run_with_firewall_claim(
        control_indices, seq_len=6)
    for i in control_indices:
        assert torch.allclose(y[0, i], y_perturbed[0, i], atol=1e-6), (
            f"control position {i} changed under content perturbation")


def test_control_output_invariant_single_control():
    control_indices = [3]
    y, y_perturbed, kind = _run_with_firewall_claim(
        control_indices, seq_len=6)
    assert torch.allclose(y[0, 3], y_perturbed[0, 3], atol=1e-6)


def test_control_output_invariant_multiple_controls():
    control_indices = [0, 2, 5]
    y, y_perturbed, kind = _run_with_firewall_claim(
        control_indices, seq_len=7)
    for i in control_indices:
        assert torch.allclose(y[0, i], y_perturbed[0, i], atol=1e-6), (
            f"control position {i} changed")


def test_control_output_invariant_with_causal_schema():
    """Claim holds regardless of causal flag."""
    attn = small_attention()
    attn.eval()
    kind = [TypedKind.CONTENT, TypedKind.CONTROL, TypedKind.CONTENT,
            TypedKind.CONTROL, TypedKind.CONTENT]
    x = torch.randn(1, 5, 16)
    x_perturbed = x.clone()
    for i in (0, 2, 4):
        x_perturbed[0, i] = torch.randn(16)

    schema = AttentionSchema(
        name="causal", content_attends_control=True, causal=True)
    y = attn(x, kind, schema)
    y_perturbed = attn(x_perturbed, kind, schema)
    for i in (1, 3):
        assert torch.allclose(y[0, i], y_perturbed[0, i], atol=1e-6)


def test_control_output_invariant_with_content_attends_control_false():
    """Claim holds regardless of content_attends_control flag."""
    attn = small_attention()
    attn.eval()
    kind = [TypedKind.CONTENT, TypedKind.CONTROL, TypedKind.CONTENT,
            TypedKind.CONTROL]
    x = torch.randn(1, 4, 16)
    x_perturbed = x.clone()
    for i in (0, 2):
        x_perturbed[0, i] = torch.randn(16)

    schema = AttentionSchema(
        name="no_content_to_control", content_attends_control=False,
        causal=False)
    y = attn(x, kind, schema)
    y_perturbed = attn(x_perturbed, kind, schema)
    for i in (1, 3):
        assert torch.allclose(y[0, i], y_perturbed[0, i], atol=1e-6)


def test_content_output_does_change_when_content_attends_control_true():
    """Sanity check: when content attends control, content output DOES
    depend on control values (the claim is specific to control outputs)."""
    attn = small_attention()
    attn.eval()
    kind = [TypedKind.CONTENT, TypedKind.CONTROL, TypedKind.CONTENT]
    x = torch.randn(1, 3, 16)
    x_perturbed = x.clone()
    x_perturbed[0, 1] = torch.randn(16)   # perturb control
    schema = AttentionSchema(
        name="t", content_attends_control=True, causal=False)
    y = attn(x, kind, schema)
    y_perturbed = attn(x_perturbed, kind, schema)
    # Content position 0 attends to control position 1, so its output
    # should change.
    assert not torch.allclose(y[0, 0], y_perturbed[0, 0], atol=1e-6)
