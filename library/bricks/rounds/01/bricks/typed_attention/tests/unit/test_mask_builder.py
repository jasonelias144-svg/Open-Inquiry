import torch
from typed_attention import (
    AttentionSchema, TypedKind, build_mask, normalize_kind,
)


def _schema(**kwargs):
    defaults = dict(
        name="test",
        content_attends_control=True,
        causal=False,
    )
    defaults.update(kwargs)
    return AttentionSchema(**defaults)


def test_normalize_kind_str():
    assert normalize_kind("content") == "content"
    assert normalize_kind("control") == "control"
    assert normalize_kind("anything-else") == "content"


def test_normalize_kind_enum():
    assert normalize_kind(TypedKind.CONTENT) == "content"
    assert normalize_kind(TypedKind.CONTROL) == "control"


def test_normalize_kind_token_kind_like():
    """Objects with a .value attribute normalize by value."""
    class FakeTokenKind:
        def __init__(self, value):
            self.value = value
    assert normalize_kind(FakeTokenKind("control")) == "control"
    assert normalize_kind(FakeTokenKind("content")) == "content"
    assert normalize_kind(FakeTokenKind("special")) == "content"


def test_mask_control_attends_only_to_control():
    """The firewall: control rows have True only for control columns."""
    kind = [TypedKind.CONTENT, TypedKind.CONTROL, TypedKind.CONTENT,
            TypedKind.CONTROL]
    mask = build_mask(kind, _schema())
    # Control positions: 1, 3. Their rows should be True only at columns 1, 3.
    assert mask[1, 0].item() is False    # control->content: forbidden
    assert mask[1, 1].item() is True
    assert mask[1, 2].item() is False
    assert mask[1, 3].item() is True
    assert mask[3, 0].item() is False
    assert mask[3, 1].item() is True
    assert mask[3, 2].item() is False
    assert mask[3, 3].item() is True


def test_mask_content_attends_control_if_allowed():
    kind = [TypedKind.CONTENT, TypedKind.CONTROL]
    mask = build_mask(kind, _schema(content_attends_control=True))
    # Content position 0: attends to itself (content) and to control at 1
    assert mask[0, 0].item() is True
    assert mask[0, 1].item() is True


def test_mask_content_does_not_attend_control_if_disallowed():
    kind = [TypedKind.CONTENT, TypedKind.CONTROL]
    mask = build_mask(kind, _schema(content_attends_control=False))
    assert mask[0, 0].item() is True
    assert mask[0, 1].item() is False    # schema forbids content->control


def test_mask_causal():
    kind = [TypedKind.CONTENT, TypedKind.CONTENT, TypedKind.CONTENT]
    mask = build_mask(kind, _schema(causal=True))
    # Lower triangular
    assert mask[0, 0].item() is True
    assert mask[0, 1].item() is False
    assert mask[0, 2].item() is False
    assert mask[1, 0].item() is True
    assert mask[1, 1].item() is True
    assert mask[1, 2].item() is False
    assert mask[2, 0].item() is True
    assert mask[2, 1].item() is True
    assert mask[2, 2].item() is True


def test_mask_causal_and_firewall():
    """Causal + firewall: control attends only to earlier control."""
    kind = [TypedKind.CONTROL, TypedKind.CONTENT, TypedKind.CONTROL]
    mask = build_mask(kind, _schema(causal=True))
    # Control at 0: attends to itself (0) only (control→control, causal)
    assert mask[0, 0].item() is True
    assert mask[0, 1].item() is False
    assert mask[0, 2].item() is False
    # Control at 2: attends to 0 and 2 (both control, both <= 2)
    assert mask[2, 0].item() is True
    assert mask[2, 1].item() is False
    assert mask[2, 2].item() is True


def test_mask_diagonal_always_true():
    """Invariant: mask[i, i] == True for all i, all kinds."""
    for causal in (False, True):
        for cac in (False, True):
            for kind in [
                [TypedKind.CONTENT, TypedKind.CONTENT],
                [TypedKind.CONTROL, TypedKind.CONTROL],
                [TypedKind.CONTENT, TypedKind.CONTROL,
                 TypedKind.CONTENT, TypedKind.CONTROL],
                [TypedKind.CONTROL, TypedKind.CONTENT],
            ]:
                mask = build_mask(kind, _schema(causal=causal,
                                                content_attends_control=cac))
                diag = torch.diagonal(mask)
                assert diag.all(), (
                    f"diagonal not all-True for kind={kind}, "
                    f"causal={causal}, cac={cac}: {mask}")


def test_mask_shape():
    kind = [TypedKind.CONTENT, TypedKind.CONTROL, TypedKind.CONTENT]
    mask = build_mask(kind, _schema())
    assert mask.shape == (3, 3)
    assert mask.dtype == torch.bool
