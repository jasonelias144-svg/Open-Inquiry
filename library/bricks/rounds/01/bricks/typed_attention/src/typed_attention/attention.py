import math
from typing import Sequence

import torch
import torch.nn as nn

from .mask import build_mask
from .schema import AttentionSchema


class TypedAttention(nn.Module):
    """Multi-head attention with a typed firewall mask.

    Standard Q/K/V/O projections. The forward pass takes a `kind` vector
    (one entry per position) and an `AttentionSchema`. The effective mask
    is built by `build_mask` and applied before softmax.
    """
    def __init__(self, d_model: int, n_heads: int):
        super().__init__()
        if d_model % n_heads != 0:
            raise ValueError(
                f"d_model ({d_model}) must be divisible by n_heads "
                f"({n_heads})")
        self.d_model = d_model
        self.n_heads = n_heads
        self.d_head = d_model // n_heads

        self.W_Q = nn.Linear(d_model, d_model, bias=False)
        self.W_K = nn.Linear(d_model, d_model, bias=False)
        self.W_V = nn.Linear(d_model, d_model, bias=False)
        self.W_O = nn.Linear(d_model, d_model, bias=False)

    def forward(self, x: torch.Tensor, kind: Sequence,
                schema: AttentionSchema,
                return_weights: bool = False):
        if x.dim() != 3:
            raise ValueError(
                f"expected x of shape (batch, seq_len, d_model), "
                f"got {tuple(x.shape)}")
        B, T, D = x.shape
        if len(kind) != T:
            raise ValueError(
                f"len(kind)={len(kind)} != seq_len={T}")

        # Build the mask once for all batch items (same kind across batch).
        mask = build_mask(kind, schema).to(x.device)

        Q = self.W_Q(x)          # (B, T, D)
        K = self.W_K(x)
        V = self.W_V(x)

        # (B, T, D) -> (B, H, T, d_head)
        Q = Q.view(B, T, self.n_heads, self.d_head).transpose(1, 2)
        K = K.view(B, T, self.n_heads, self.d_head).transpose(1, 2)
        V = V.view(B, T, self.n_heads, self.d_head).transpose(1, 2)

        # (B, H, T, T)
        logits = (Q @ K.transpose(-2, -1)) / math.sqrt(self.d_head)

        # Apply mask: masked-out edges go to -inf before softmax.
        # Use -inf (not finfo.min) so that softmax truly zeroes them.
        # Invariant: mask[i, i] is True for all i, so no row is all-masked.
        neg_inf = float("-inf")
        logits = logits.masked_fill(~mask.unsqueeze(0).unsqueeze(0), neg_inf)

        attn = torch.softmax(logits, dim=-1)     # (B, H, T, T)

        out = attn @ V                            # (B, H, T, d_head)
        out = out.transpose(1, 2).reshape(B, T, D)
        out = self.W_O(out)                       # (B, T, D)

        if return_weights:
            return out, attn
        return out
