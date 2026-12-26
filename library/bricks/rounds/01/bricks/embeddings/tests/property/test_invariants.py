"""Property tests: output dtype, no NaN, gradient finiteness."""
import torch
from tests._helpers import small_embedding


def test_no_nan_over_random_inputs():
    emb = small_embedding()
    rng = torch.Generator().manual_seed(0)
    for _ in range(20):
        b = int(torch.randint(1, 5, (1,), generator=rng).item())
        t = int(torch.randint(1, 10, (1,), generator=rng).item())
        ids = torch.randint(0, 16, (b, t), generator=rng)
        out = emb(ids)
        assert torch.isfinite(out).all()


def test_gradients_finite_over_random_inputs():
    emb = small_embedding()
    rng = torch.Generator().manual_seed(1)
    for _ in range(10):
        b = int(torch.randint(1, 4, (1,), generator=rng).item())
        t = int(torch.randint(1, 8, (1,), generator=rng).item())
        ids = torch.randint(0, 16, (b, t), generator=rng)
        emb.zero_grad()
        out = emb(ids)
        out.sum().backward()
        assert torch.isfinite(emb.token.embed.weight.grad).all()


def test_deterministic_over_random_inputs():
    emb = small_embedding()
    emb.eval()
    rng = torch.Generator().manual_seed(2)
    for _ in range(10):
        ids = torch.randint(0, 16, (2, 5), generator=rng)
        out1 = emb(ids)
        out2 = emb(ids)
        assert torch.equal(out1, out2)
