import torch
from control_gate import ControlGate
from tests._helpers import three_schemas


def test_deterministic_in_eval():
    gate = ControlGate(d_model=8, schema_registry=three_schemas(), top_k=1)
    gate.eval()
    cs = torch.randn(4, 8)
    out1 = gate(cs)
    out2 = gate(cs)
    assert torch.equal(out1.selected_indices, out2.selected_indices)
    assert torch.allclose(out1.weights, out2.weights, atol=1e-7)


def test_tie_breaking_prefers_lower_index():
    """If all scores are equal, torch.topk picks lower indices."""
    gate = ControlGate(d_model=4, schema_registry=three_schemas(), top_k=1)
    # Zero the weights so all scores are equal (bias only)
    with torch.no_grad():
        gate.router.weight.zero_()
        gate.router.bias.zero_()
    cs = torch.zeros(1, 4)
    out = gate(cs)
    # All scores are 0 -> torch.topk picks index 0 first
    assert out.selected_indices[0, 0].item() == 0


def test_same_control_state_same_selection():
    gate = ControlGate(d_model=8, schema_registry=three_schemas(), top_k=2)
    gate.eval()
    cs = torch.randn(1, 8)
    out1 = gate(cs)
    out2 = gate(cs)
    assert torch.equal(out1.selected_indices, out2.selected_indices)
