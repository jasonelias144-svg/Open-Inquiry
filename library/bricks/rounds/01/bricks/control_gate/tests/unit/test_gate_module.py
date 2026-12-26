import torch
import pytest
from control_gate import ControlGate, GateOutput
from tests._helpers import three_schemas


def test_forward_shape_and_fields():
    gate = ControlGate(d_model=8, schema_registry=three_schemas(), top_k=1)
    cs = torch.randn(2, 8)
    out = gate(cs)
    assert isinstance(out, GateOutput)
    assert out.scores.shape == (2, 3)
    assert out.selected_indices.shape == (2, 1)
    assert out.weights.shape == (2, 1)
    assert out.aux_loss.dim() == 0    # scalar


def test_weights_sum_to_one():
    gate = ControlGate(d_model=8, schema_registry=three_schemas(), top_k=2)
    cs = torch.randn(4, 8)
    out = gate(cs)
    sums = out.weights.sum(dim=-1)
    assert torch.allclose(sums, torch.ones_like(sums), atol=1e-5)


def test_selected_indices_distinct():
    gate = ControlGate(d_model=8, schema_registry=three_schemas(), top_k=2)
    cs = torch.randn(4, 8)
    out = gate(cs)
    for row in out.selected_indices:
        assert len(set(row.tolist())) == 2


def test_top_k_too_large_raises():
    with pytest.raises(ValueError):
        ControlGate(d_model=8, schema_registry=three_schemas(), top_k=5)


def test_top_k_zero_raises():
    with pytest.raises(ValueError):
        ControlGate(d_model=8, schema_registry=three_schemas(), top_k=0)


def test_num_hidden_negative_raises():
    with pytest.raises(ValueError):
        ControlGate(d_model=8, schema_registry=three_schemas(), num_hidden=-1)


def test_bad_registry_type_raises():
    with pytest.raises(TypeError):
        ControlGate(d_model=8, schema_registry=["not a registry"])


def test_mlp_router():
    gate = ControlGate(d_model=8, schema_registry=three_schemas(),
                       top_k=1, num_hidden=16)
    cs = torch.randn(2, 8)
    out = gate(cs)
    assert out.scores.shape == (2, 3)


def test_forward_wrong_dim_raises():
    gate = ControlGate(d_model=8, schema_registry=three_schemas(), top_k=1)
    with pytest.raises(ValueError):
        gate(torch.randn(2, 3, 8))    # 3D


def test_forward_wrong_d_model_raises():
    gate = ControlGate(d_model=8, schema_registry=three_schemas(), top_k=1)
    with pytest.raises(ValueError):
        gate(torch.randn(2, 16))      # wrong d_model


def test_selected_schema_names():
    gate = ControlGate(d_model=8, schema_registry=three_schemas(), top_k=1)
    cs = torch.randn(2, 8)
    out = gate(cs)
    names = out.selected_schema_names(gate.schema_registry)
    assert len(names) == 2
    assert all(len(row) == 1 for row in names)
    # Each name is a valid schema name
    all_names = set(gate.schema_registry.names())
    for row in names:
        for n in row:
            assert n in all_names


def test_gradient_flows_through_router():
    gate = ControlGate(d_model=8, schema_registry=three_schemas(), top_k=1)
    cs = torch.randn(2, 8)
    out = gate(cs)
    out.aux_loss.backward()
    for p in gate.parameters():
        assert p.grad is not None
        assert torch.isfinite(p.grad).all()
