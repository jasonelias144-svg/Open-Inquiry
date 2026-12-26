"""Property tests: determinism, firewall invariant across random inputs."""
import random
import torch
from typed_attention import AttentionSchema, TypedKind, build_mask
from tests._helpers import small_attention


def _random_kind(n, rng):
    return [TypedKind.CONTROL if rng.random() < 0.3 else TypedKind.CONTENT
            for _ in range(n)]


def test_firewall_holds_for_random_kinds():
    rng = random.Random(0)
    for _ in range(50):
        n = rng.randint(2, 8)
        kind = _random_kind(n, rng)
        for causal in (False, True):
            for cac in (False, True):
                schema = AttentionSchema(
                    name="p", content_attends_control=cac, causal=causal)
                mask = build_mask(kind, schema)
                for i, ki in enumerate(kind):
                    if ki is TypedKind.CONTROL:
                        for j, kj in enumerate(kind):
                            if mask[i, j].item():
                                assert kj is TypedKind.CONTROL, (
                                    f"firewall violated: control {i} "
                                    f"attends to non-control {j}")


def test_mask_diagonal_always_true_random():
    rng = random.Random(1)
    for _ in range(50):
        n = rng.randint(2, 8)
        kind = _random_kind(n, rng)
        for causal in (False, True):
            for cac in (False, True):
                schema = AttentionSchema(
                    name="p", content_attends_control=cac, causal=causal)
                mask = build_mask(kind, schema)
                assert torch.diagonal(mask).all(), (
                    f"diagonal not True for kind={kind}, causal={causal}")


def test_attention_deterministic_eval():
    attn = small_attention()
    attn.eval()
    kind = [TypedKind.CONTENT, TypedKind.CONTROL, TypedKind.CONTENT]
    schema = AttentionSchema(
        name="t", content_attends_control=True, causal=False)
    x = torch.randn(2, 3, 16)
    out1 = attn(x, kind, schema)
    out2 = attn(x, kind, schema)
    assert torch.equal(out1, out2)


def test_no_nan_over_random_inputs():
    attn = small_attention()
    rng = random.Random(2)
    for _ in range(20):
        n = rng.randint(2, 6)
        kind = _random_kind(n, rng)
        schema = AttentionSchema(
            name="t", content_attends_control=True, causal=False)
        x = torch.randn(1, n, 16)
        out = attn(x, kind, schema)
        assert torch.isfinite(out).all()
