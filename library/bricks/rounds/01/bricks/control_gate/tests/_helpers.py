import torch
from typed_attention import (
    AttentionSchema, SchemaRegistry, TypedKind, Wiring,
)


def three_schemas() -> SchemaRegistry:
    return SchemaRegistry([
        AttentionSchema("sees_control", True, False, Wiring.BOTH),
        AttentionSchema("strict", False, True, Wiring.CONTENT_STREAM),
        AttentionSchema("causal", True, True, Wiring.BOTH),
    ])


def sample_kind() -> list[TypedKind]:
    return [
        TypedKind.CONTENT, TypedKind.CONTENT, TypedKind.CONTROL,
        TypedKind.CONTENT, TypedKind.CONTROL, TypedKind.CONTENT,
    ]
