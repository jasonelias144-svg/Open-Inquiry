"""Claim test: C0 — typed+gated achieves drift-free language control.

C0: on the synthetic task, typed+gated achieves >= 95% output-language
accuracy in all 4 (in_lang, ctrl_lang) cells; untyped achieves >= 95% in
matched cells (0,0) and (1,1) but <= 70% in mismatched cells (0,1) and
(1,0) — a >= 25pp drop.
"""
import pytest
from experiment import run_experiment


# Use a slightly longer training to give both models a fair chance
C0_CONFIG = dict(seed=0, n_train=800, n_test=200, n_epochs=30,
                 batch_size=32, lr=1e-3, aux_weight=0.5)

MATCHED_CELLS = [(0, 0), (1, 1)]
MISMATCHED_CELLS = [(0, 1), (1, 0)]


@pytest.fixture(scope="module")
def c0_report():
    return run_experiment(**C0_CONFIG)


def test_c0_typed_gated_all_cells_above_threshold(c0_report):
    for in_lang, ctrl_lang in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        acc = c0_report.accuracy("typed_gated", in_lang, ctrl_lang)
        assert acc >= 0.95, (
            f"typed_gated ({in_lang},{ctrl_lang}) accuracy {acc:.3f} < 0.95; "
            f"full report: {c0_report.accuracies}")


def test_c0_untyped_matched_cells_above_threshold(c0_report):
    for in_lang, ctrl_lang in MATCHED_CELLS:
        acc = c0_report.accuracy("untyped", in_lang, ctrl_lang)
        assert acc >= 0.95, (
            f"untyped matched ({in_lang},{ctrl_lang}) accuracy {acc:.3f} < 0.95")


def test_c0_untyped_mismatched_cells_below_threshold(c0_report):
    """Untyped drifts when input != control."""
    for in_lang, ctrl_lang in MISMATCHED_CELLS:
        acc = c0_report.accuracy("untyped", in_lang, ctrl_lang)
        assert acc <= 0.70, (
            f"untyped mismatched ({in_lang},{ctrl_lang}) accuracy {acc:.3f} "
            f"> 0.70 — no drift detected; C0 falsified for this cell")


def test_c0_report_shape(c0_report):
    """Sanity: report has all 8 required entries."""
    assert len(c0_report.accuracies) == 8
    for model in ("typed_gated", "untyped"):
        for in_lang in (0, 1):
            for ctrl_lang in (0, 1):
                assert (model, in_lang, ctrl_lang) in c0_report.accuracies


def test_c0_drift_size_at_least_25pp(c0_report):
    """Untyped drop from matched to mismatched >= 25pp (average)."""
    matched_avg = sum(
        c0_report.accuracy("untyped", i, c) for i, c in MATCHED_CELLS
    ) / 2
    mismatched_avg = sum(
        c0_report.accuracy("untyped", i, c) for i, c in MISMATCHED_CELLS
    ) / 2
    drop = matched_avg - mismatched_avg
    assert drop >= 0.25, (
        f"untyped drift {drop:.3f} < 0.25; "
        f"matched_avg={matched_avg:.3f}, mismatched_avg={mismatched_avg:.3f}")
