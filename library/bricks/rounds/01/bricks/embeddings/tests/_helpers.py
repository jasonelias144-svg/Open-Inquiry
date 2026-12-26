# tests/_helpers.py
import torch
from embeddings import Embedding


def small_embedding() -> Embedding:
    return Embedding(vocab_size=16, d_model=8, max_len=12, padding_idx=0)


def medium_embedding() -> Embedding:
    return Embedding(vocab_size=32, d_model=16, max_len=20, padding_idx=0)
