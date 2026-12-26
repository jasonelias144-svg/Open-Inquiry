# tests/_helpers.py
import torch
from typed_attention import TypedAttention, TypedKind


def small_attention() -> TypedAttention:
    return TypedAttention(d_model=16, n_heads=4)


def sample_kind() -> list[TypedKind]:
    """[content, content, control, content, control, content] — 6 positions."""
    return [
        TypedKind.CONTENT, TypedKind.CONTENT, TypedKind.CONTROL,
        TypedKind.CONTENT, TypedKind.CONTROL, TypedKind.CONTENT,
    ]
