import torch
import torch.nn as nn


class TokenEmbedding(nn.Module):
    """Learned token lookup table.

    Padding behavior: if `padding_idx` is set, that token's embedding vector
    is zeroed (standard nn.Embedding behavior). Position encoding (in the
    parent Embedding) still applies.
    """
    def __init__(self, vocab_size: int, d_model: int,
                 padding_idx: int | None = None):
        super().__init__()
        self.vocab_size = vocab_size
        self.d_model = d_model
        self.embed = nn.Embedding(vocab_size, d_model, padding_idx=padding_idx)

    def forward(self, ids: torch.LongTensor) -> torch.FloatTensor:
        return self.embed(ids)
