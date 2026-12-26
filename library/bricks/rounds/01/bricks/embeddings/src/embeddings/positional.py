import math
import torch
import torch.nn as nn


class PositionalEncoding(nn.Module):
    """Sinusoidal positional encoding (Vaswani et al., 2017, §3.5).

    PE(p, 2i)   = sin(p / 10000^(2i/d_model))
    PE(p, 2i+1) = cos(p / 10000^(2i/d_model))

    The encoding is deterministic and stateless: no parameters, one buffer.
    Injectivity over integer positions is a mathematical fact for
    sinusoidal PE (at position `p`, the pair (sin(p), cos(p)) at the highest
    frequency distinguishes `p` from any other integer `q`).
    """
    def __init__(self, d_model: int, max_len: int):
        super().__init__()
        if d_model % 2 != 0:
            raise ValueError(
                f"d_model must be even for sinusoidal PE, got {d_model}")
        self.d_model = d_model
        self.max_len = max_len

        position = torch.arange(max_len, dtype=torch.float32).unsqueeze(1)
        # 2i values from 0 to d_model - 2
        div_term = torch.exp(
            torch.arange(0, d_model, 2, dtype=torch.float32) *
            (-math.log(10000.0) / d_model))
        pe = torch.zeros(max_len, d_model)
        pe[:, 0::2] = torch.sin(position * div_term)
        pe[:, 1::2] = torch.cos(position * div_term)
        self.register_buffer("pe", pe)

    def forward(self, seq_len: int) -> torch.Tensor:
        if seq_len > self.max_len:
            raise ValueError(
                f"seq_len {seq_len} exceeds max_len {self.max_len}")
        return self.pe[:seq_len]


class LearnedPositionalEncoding(nn.Module):
    """Learned positional encoding: nn.Embedding over position indices."""
    def __init__(self, d_model: int, max_len: int):
        super().__init__()
        self.d_model = d_model
        self.max_len = max_len
        self.pe = nn.Embedding(max_len, d_model)
        self.register_buffer("positions", torch.arange(max_len))

    def forward(self, seq_len: int) -> torch.Tensor:
        if seq_len > self.max_len:
            raise ValueError(
                f"seq_len {seq_len} exceeds max_len {self.max_len}")
        return self.pe(self.positions[:seq_len])
