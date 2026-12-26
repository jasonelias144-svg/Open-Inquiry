import pytest
from typed_attention import (
    AttentionSchema, SchemaRegistry, Wiring,
)


def test_schema_valid():
    s = AttentionSchema(
        name="content_sees_control",
        content_attends_control=True,
        causal=False,
    )
    assert s.name == "content_sees_control"
    assert s.wiring is Wiring.BOTH


def test_schema_empty_name_raises():
    with pytest.raises(ValueError):
        AttentionSchema(name="", content_attends_control=True, causal=False)


def test_schema_non_bool_flags_raise():
    with pytest.raises(ValueError):
        AttentionSchema(name="x", content_attends_control=1, causal=False)
    with pytest.raises(ValueError):
        AttentionSchema(name="x", content_attends_control=True, causal="no")


def test_schema_bad_wiring_raises():
    with pytest.raises(ValueError):
        AttentionSchema(name="x", content_attends_control=True,
                        causal=False, wiring="both")


def test_schema_is_frozen():
    s = AttentionSchema(name="x", content_attends_control=True, causal=False)
    with pytest.raises(Exception):
        s.name = "y"   # frozen dataclass


def test_registry_get_and_names():
    s1 = AttentionSchema(name="a", content_attends_control=True, causal=False)
    s2 = AttentionSchema(name="b", content_attends_control=False, causal=True)
    reg = SchemaRegistry([s1, s2])
    assert reg.get("a") is s1
    assert reg.get("b") is s2
    assert reg.names() == ["a", "b"]
    assert [s.name for s in reg.all()] == ["a", "b"]


def test_registry_duplicate_raises():
    s1 = AttentionSchema(name="a", content_attends_control=True, causal=False)
    s2 = AttentionSchema(name="a", content_attends_control=False, causal=True)
    with pytest.raises(ValueError):
        SchemaRegistry([s1, s2])


def test_registry_empty_raises():
    with pytest.raises(ValueError):
        SchemaRegistry([])


def test_registry_unknown_get_raises():
    s = AttentionSchema(name="a", content_attends_control=True, causal=False)
    reg = SchemaRegistry([s])
    with pytest.raises(KeyError):
        reg.get("b")
