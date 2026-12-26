"""Composition: Brick 3 (typed_attention) -> Brick 4 (control_gate)."""
import torch
from typed_attention import TypedAttention, TypedKind
from control_gate import ControlGate
from tests._helpers import three_schemas, sample_kind


def test_typed_attention_to_gate_shape():
    schemas = three_schemas()
    attn = TypedAttention(d_model=16, n_heads=4)
    gate = ControlGate(d_model=16, schema_registry=schemas, top_k=1)
    x = torch.randn(2, 6, 16)
    kind = sample_kind()
    h = attn(x, kind, schemas.get("sees_control"))
    out = gate.forward_from_hidden(h, kind)
    assert out.selected_indices.shape == (2, 1)
    assert out.scores.shape == (2, 3)


def test_full_pipeline_end_to_end():
    """x -> typed_attention -> extract control_state -> gate -> schema names."""
    schemas = three_schemas()
    attn = TypedAttention(d_model=16, n_heads=4)
    gate = ControlGate(d_model=16, schema_registry=schemas, top_k=1)
    x = torch.randn(1, 6, 16)
    kind = sample_kind()
    h = attn(x, kind, schemas.get("sees_control"))
    out = gate.forward_from_hidden(h, kind)
    names = out.selected_schema_names(schemas)
    assert len(names) == 1
    assert names[0][0] in schemas.names()
