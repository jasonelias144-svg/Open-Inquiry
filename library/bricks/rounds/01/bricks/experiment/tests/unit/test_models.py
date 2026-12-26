import torch
from experiment import TypedGatedModel, UntypedModel
from experiment.data import VOCAB_SIZE


def test_typed_model_forward_shape():
    m = TypedGatedModel()
    ids = torch.tensor([[1, 10, 11, 12, 3, 30, 3]])
    kind = ["content", "content", "content", "content",
            "content", "control", "content"]
    logits = m(ids, kind)
    assert logits.shape == (1, 7, VOCAB_SIZE)


def test_untyped_model_forward_shape():
    m = UntypedModel()
    ids = torch.tensor([[1, 10, 11, 12, 3, 30, 3]])
    logits = m(ids)
    assert logits.shape == (1, 7, VOCAB_SIZE)


def test_typed_model_has_lang_bias():
    m = TypedGatedModel()
    assert hasattr(m, "lang_bias")
    assert m.lang_bias.shape[0] == 2   # 2 schemas


def test_untyped_has_no_gate_or_lang_bias():
    m = UntypedModel()
    assert not hasattr(m, "gate")
    assert not hasattr(m, "lang_bias")


def test_typed_model_forward_with_aux():
    m = TypedGatedModel()
    ids = torch.tensor([[1, 10, 11, 12, 3, 30, 3]])
    kind = ["content", "content", "content", "content",
            "content", "control", "content"]
    logits, gate_scores = m.forward_with_aux(ids, kind)
    assert logits.shape == (1, 7, VOCAB_SIZE)
    assert gate_scores.shape == (1, 2)   # 2 schemas
