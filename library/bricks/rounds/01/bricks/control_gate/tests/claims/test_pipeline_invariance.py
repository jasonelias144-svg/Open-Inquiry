"""Claim test: schema selection is invariant to content perturbation when
control tokens are held fixed, through the full typed-attention + gate pipeline.
"""
import torch
from typed_attention import TypedAttention, TypedKind
from control_gate import ControlGate
from tests._helpers import three_schemas


def _kind(n: int, control_indices: list[int]) -> list[TypedKind]:
    return [TypedKind.CONTROL if i in control_indices else TypedKind.CONTENT
            for i in range(n)]


def _run_pipeline(x, kind, attn, gate, schema):
    h = attn(x, kind, schema)
    return gate.forward_from_hidden(h, kind)


def test_selection_invariant_under_content_perturbation_basic():
    """Hold control fixed, perturb content, assert same schema selection."""
    schemas = three_schemas()
    attn = TypedAttention(d_model=16, n_heads=4)
    gate = ControlGate(d_model=16, schema_registry=schemas, top_k=1)
    attn.eval()
    gate.eval()

    control_indices = [2, 4]
    kind = _kind(6, control_indices)

    torch.manual_seed(0)
    x = torch.randn(1, 6, 16)
    x_perturbed = x.clone()
    for i in range(6):
        if i not in control_indices:
            x_perturbed[0, i] = torch.randn(16)

    schema = schemas.get("sees_control")
    out1 = _run_pipeline(x, kind, attn, gate, schema)
    out2 = _run_pipeline(x_perturbed, kind, attn, gate, schema)

    # Claim: identical selection
    assert torch.equal(out1.selected_indices, out2.selected_indices)
    assert torch.allclose(out1.weights, out2.weights, atol=1e-6)


def test_selection_invariant_multiple_control_positions():
    schemas = three_schemas()
    attn = TypedAttention(d_model=16, n_heads=4)
    gate = ControlGate(d_model=16, schema_registry=schemas, top_k=2)
    attn.eval()
    gate.eval()

    kind = _kind(7, [0, 3, 5])
    torch.manual_seed(1)
    x = torch.randn(1, 7, 16)
    x_perturbed = x.clone()
    for i in [1, 2, 4, 6]:
        x_perturbed[0, i] = torch.randn(16)

    schema = schemas.get("sees_control")
    out1 = _run_pipeline(x, kind, attn, gate, schema)
    out2 = _run_pipeline(x_perturbed, kind, attn, gate, schema)

    assert torch.equal(out1.selected_indices, out2.selected_indices)
    assert torch.allclose(out1.weights, out2.weights, atol=1e-6)


def test_selection_invariant_with_strict_schema():
    """Also holds when content_attends_control is False."""
    schemas = three_schemas()
    attn = TypedAttention(d_model=16, n_heads=4)
    gate = ControlGate(d_model=16, schema_registry=schemas, top_k=1)
    attn.eval()
    gate.eval()

    kind = _kind(6, [2, 4])
    torch.manual_seed(2)
    x = torch.randn(1, 6, 16)
    x_perturbed = x.clone()
    for i in [0, 1, 3, 5]:
        x_perturbed[0, i] = torch.randn(16)

    schema = schemas.get("strict")   # content_attends_control=False
    out1 = _run_pipeline(x, kind, attn, gate, schema)
    out2 = _run_pipeline(x_perturbed, kind, attn, gate, schema)

    assert torch.equal(out1.selected_indices, out2.selected_indices)


def test_selection_invariant_batched():
    """Claim holds per batch item."""
    schemas = three_schemas()
    attn = TypedAttention(d_model=16, n_heads=4)
    gate = ControlGate(d_model=16, schema_registry=schemas, top_k=1)
    attn.eval()
    gate.eval()

    kind = _kind(6, [2, 4])
    torch.manual_seed(3)
    x = torch.randn(3, 6, 16)
    x_perturbed = x.clone()
    for b in range(3):
        for i in [0, 1, 3, 5]:
            x_perturbed[b, i] = torch.randn(16)

    schema = schemas.get("sees_control")
    out1 = _run_pipeline(x, kind, attn, gate, schema)
    out2 = _run_pipeline(x_perturbed, kind, attn, gate, schema)

    assert torch.equal(out1.selected_indices, out2.selected_indices)
    assert torch.allclose(out1.weights, out2.weights, atol=1e-6)


def test_selection_does_change_when_control_changes():
    """Sanity: if CONTROL values change, selection CAN change (not a bug)."""
    schemas = three_schemas()
    attn = TypedAttention(d_model=16, n_heads=4)
    gate = ControlGate(d_model=16, schema_registry=schemas, top_k=1)
    attn.eval()
    gate.eval()

    kind = _kind(6, [2, 4])
    torch.manual_seed(4)
    x = torch.randn(1, 6, 16)
    x_ctrl_perturbed = x.clone()
    x_ctrl_perturbed[0, 2] = torch.randn(16)    # perturb CONTROL position
    x_ctrl_perturbed[0, 4] = torch.randn(16)

    schema = schemas.get("sees_control")
    out1 = _run_pipeline(x, kind, attn, gate, schema)
    out2 = _run_pipeline(x_ctrl_perturbed, kind, attn, gate, schema)

    # Scores should differ (control state changed). Whether selection
    # changes depends on the router; what we can say is that scores differ.
    assert not torch.allclose(out1.scores, out2.scores, atol=1e-6)
