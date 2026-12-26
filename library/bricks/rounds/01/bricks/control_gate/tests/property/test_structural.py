import random
import torch
from control_gate import ControlGate, extract_control_state
from typed_attention import TypedKind
from tests._helpers import three_schemas


def test_weights_valid_over_random_inputs():
    gate = ControlGate(d_model=8, schema_registry=three_schemas(), top_k=2)
    rng = torch.Generator().manual_seed(0)
    for _ in range(20):
        B = int(torch.randint(1, 5, (1,), generator=rng).item())
        cs = torch.randn(B, 8, generator=rng)
        out = gate(cs)
        assert (out.weights >= 0).all()
        sums = out.weights.sum(dim=-1)
        assert torch.allclose(sums, torch.ones_like(sums), atol=1e-5)


def test_no_nan_over_random_inputs():
    gate = ControlGate(d_model=8, schema_registry=three_schemas(), top_k=1)
    rng = torch.Generator().manual_seed(1)
    for _ in range(20):
        B = int(torch.randint(1, 5, (1,), generator=rng).item())
        T = int(torch.randint(2, 8, (1,), generator=rng).item())
        h = torch.randn(B, T, 8, generator=rng)
        kind = [TypedKind.CONTROL if i == 0 else TypedKind.CONTENT
                for i in range(T)]
        out = gate.forward_from_hidden(h, kind)
        assert torch.isfinite(out.scores).all()
        assert torch.isfinite(out.weights).all()
