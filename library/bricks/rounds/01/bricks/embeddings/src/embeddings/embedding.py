import torch
import torch.nn as nn

from .token_embedding import TokenEmbedding
from .positional import PositionalEncoding, LearnedPositionalEncoding


class Embedding(nn.Module):
    """Combined token + positional embedding.

    forward(ids): ids is (batch, seq_len) LongTensor.
    Returns (batch, seq_len, d_model) FloatTensor.
    """
    def __init__(self, vocab_size: int, d_model: int, max_len: int,
                 padding_idx: int | None = None,
                 positional: str = "sinusoidal"):
        super().__init__()
        self.vocab_size = vocab_size
        self.d_model = d_model
        self.max_len = max_len

        self.token = TokenEmbedding(vocab_size, d_model, padding_idx)
        if positional == "sinusoidal":
            self.pos = PositionalEncoding(d_model, max_len)
        elif positional == "learned":
            self.pos = LearnedPositionalEncoding(d_model, max_len)
        else:
            raise ValueError(f"unknown positional: {positional!r}")

    def forward(self, ids: torch.LongTensor) -> torch.FloatTensor:
        if ids.dim() != 2:
            raise ValueError(
                f"expected 2D ids (batch, seq_len), got shape {tuple(ids.shape)}")
        seq_len = ids.shape[1]
        if seq_len > self.max_len:
            raise ValueError(
                f"seq_len {seq_len} exceeds max_len {self.max_len}")

        tok = self.token(ids)               # (B, T, D)
        pos = self.pos(seq_len)              # (T, D)
        return tok + pos.unsqueeze(0)        # broadcast to (B, T, D)
