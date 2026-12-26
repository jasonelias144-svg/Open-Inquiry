"""Claim test: sinusoidal positional encoding is injective over [0, max_len).

This is the falsifiable claim declared in brick.yaml. If the sinusoidal
formula were miscomputed (wrong div_term exponent, wrong sin/cos pairing, etc.)
two positions would collide and this test would fail.
"""
import torch
from embeddings import PositionalEncoding


def _pairwise_min_distance(pe: torch.Tensor) -> float:
    """Minimum L2 distance between any two rows of pe (n, d)."""
    diff = pe.unsqueeze(0) - pe.unsqueeze(1)          # (n, n, d)
    dist_sq = (diff ** 2).sum(dim=-1)                 # (n, n)
    n = pe.shape[0]
    mask = ~torch.eye(n, dtype=torch.bool)
    return dist_sq[mask].sqrt().min().item()


def test_sinusoidal_pe_injective_d_model_8_max_len_16():
    pe_mod = PositionalEncoding(d_model=8, max_len=16)
    pe = pe_mod.pe  # (16, 8)
    min_dist = _pairwise_min_distance(pe)
    assert min_dist > 1e-6, f"min pairwise distance too small: {min_dist}"


def test_sinusoidal_pe_injective_d_model_64_max_len_100():
    pe_mod = PositionalEncoding(d_model=64, max_len=100)
    pe = pe_mod.pe  # (100, 64)
    min_dist = _pairwise_min_distance(pe)
    assert min_dist > 1e-6, f"min pairwise distance too small: {min_dist}"


def test_sinusoidal_pe_injective_d_model_32_max_len_64():
    pe_mod = PositionalEncoding(d_model=32, max_len=64)
    pe = pe_mod.pe
    min_dist = _pairwise_min_distance(pe)
    assert min_dist > 1e-6, f"min pairwise distance too small: {min_dist}"


def test_sinusoidal_pe_distinct_pair_at_high_positions():
    """Positions near max_len should also be distinct."""
    pe_mod = PositionalEncoding(d_model=64, max_len=200)
    pe = pe_mod.pe
    # Check the last 20 positions are mutually distinct
    tail = pe[-20:]
    min_dist = _pairwise_min_distance(tail)
    assert min_dist > 1e-6
