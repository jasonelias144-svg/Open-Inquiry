"""Property: same seed gives same experiment result."""
from experiment import run_experiment


def test_same_seed_same_accuracy():
    r1 = run_experiment(seed=7, n_train=100, n_test=40, n_epochs=3,
                        batch_size=16, lr=1e-3)
    r2 = run_experiment(seed=7, n_train=100, n_test=40, n_epochs=3,
                        batch_size=16, lr=1e-3)
    assert r1.accuracies == r2.accuracies


def test_all_accuracies_in_range():
    r = run_experiment(seed=0, n_train=100, n_test=40, n_epochs=2,
                       batch_size=16, lr=1e-3)
    for (m, i, c), acc in r.accuracies.items():
        assert 0.0 <= acc <= 1.0, f"accuracy out of range: {m} {i} {c} {acc}"


def test_report_has_all_cells():
    r = run_experiment(seed=0, n_train=100, n_test=40, n_epochs=2,
                       batch_size=16, lr=1e-3)
    for model in ("typed_gated", "untyped"):
        for in_lang in (0, 1):
            for ctrl_lang in (0, 1):
                assert (model, in_lang, ctrl_lang) in r.accuracies
