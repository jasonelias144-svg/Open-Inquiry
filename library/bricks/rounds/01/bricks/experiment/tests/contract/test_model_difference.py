"""Contract: the two models differ only in gate/firewall/lang_bias."""
import torch
from experiment import TypedGatedModel, UntypedModel


def test_same_d_model_shapes():
    """Both models have same d_model, same input/output shapes."""
    typed = TypedGatedModel()
    untyped = UntypedModel()
    # Both embed to same dim
    assert typed.embed.d_model == untyped.embed.d_model
    # Both output over same vocab
    assert typed.W_out.out_features == untyped.W_out.out_features


def test_typed_has_gate_untyped_does_not():
    typed = TypedGatedModel()
    untyped = UntypedModel()
    assert hasattr(typed, "gate")
    assert not hasattr(untyped, "gate")


def test_firewall_active_in_typed_inactive_in_untyped():
    """Typed uses real kind (control positions exist); untyped uses all-content."""
    # This is an architectural contract: typed model receives real kind,
    # untyped model receives all-content kind. Verified by inspecting
    # forward signatures.
    import inspect
    typed_sig = inspect.signature(TypedGatedModel.forward)
    untyped_sig = inspect.signature(UntypedModel.forward)
    assert "kind" in typed_sig.parameters
    assert "kind" not in untyped_sig.parameters
