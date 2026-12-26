"""Composition: full pipeline with all 4 upstream Bricks."""
import torch
from experiment import run_experiment
from experiment.models import TypedGatedModel


def test_full_pipeline_runs():
    """run_experiment exercises Bricks 1-4 end to end."""
    report = run_experiment(seed=0, n_train=100, n_test=40, n_epochs=2,
                            batch_size=16, lr=1e-3)
    assert len(report.accuracies) == 8   # 4 cells × 2 models


def test_typed_model_uses_all_bricks():
    """Instantiate TypedGatedModel and check it references Brick classes."""
    m = TypedGatedModel()
    # Has embed from Brick 2, attn from Brick 3, gate from Brick 4
    from embeddings import Embedding
    from typed_attention import TypedAttention
    from control_gate import ControlGate
    assert isinstance(m.embed, Embedding)
    assert isinstance(m.attn, TypedAttention)
    assert isinstance(m.gate, ControlGate)


def test_report_save_load_roundtrip(tmp_path):
    report = run_experiment(seed=0, n_train=100, n_test=40, n_epochs=2,
                            batch_size=16, lr=1e-3)
    path = tmp_path / "report.json"
    report.save(path)
    loaded = type(report).load(path)
    assert loaded.accuracies == report.accuracies
    assert loaded.seed == report.seed
    assert loaded.n_train == report.n_train
