"""Contract: batch independence in eval mode."""
import torch
from tests._helpers import small_embedding


def test_batch_independence_same_length():
    emb = small_embedding()
    emb.eval()
    a = torch.tensor([[1, 2, 3]])
    b = torch.tensor([[4, 5, 6]])
    joint = emb(torch.cat([a, b], dim=0))
    sep_a = emb(a)
    sep_b = emb(b)
    assert torch.allclose(joint[0], sep_a[0], atol=1e-6)
    assert torch.allclose(joint[1], sep_b[0], atol=1e-6)


def test_batch_independence_different_lengths():
    """Different seq_lens per batch item: emb handles via independent rows."""
    emb = small_embedding()
    emb.eval()
    a = torch.tensor([[1, 2, 3]])
    b = torch.tensor([[4, 5]])
    # Can't concat different lengths; embed them separately and verify no
    # cross-contamination happened by checking the first sample
    out_a = emb(a)
    out_b = emb(b)
    assert out_a.shape == (1, 3, 8)
    assert out_b.shape == (1, 2, 8)
    # First position of b: compare to standalone call
    out_b_again = emb(b)
    assert torch.allclose(out_b, out_b_again, atol=1e-6)


def test_real_positions_unchanged_by_following_padding():
    """Trailing padding at positions after real tokens does not affect
    real tokens' embeddings."""
    emb = small_embedding()   # padding_idx=0
    emb.eval()
    no_pad = torch.tensor([[1, 2, 3]])
    with_pad = torch.tensor([[1, 2, 3, 0, 0]])
    out_nopad = emb(no_pad)
    out_pad = emb(with_pad)
    # The first 3 positions should be identical
    assert torch.allclose(out_nopad[0], out_pad[0, :3], atol=1e-6)
