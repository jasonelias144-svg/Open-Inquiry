"""Orchestrate the experiment: generate, train, evaluate, report."""
import torch

from .data import generate_dataset, split_dataset
from .models import TypedGatedModel, UntypedModel
from .trainer import train_model, evaluate
from .report import ExperimentReport


def run_experiment(*,
                   seed: int = 0,
                   n_train: int = 800,
                   n_test: int = 200,
                   n_epochs: int = 30,
                   batch_size: int = 32,
                   lr: float = 1e-3,
                   device: str = "cpu",
                   aux_weight: float = 0.5) -> ExperimentReport:
    """Run C0 experiment. Deterministic given seed."""
    torch.manual_seed(seed)

    train_data = generate_dataset(n_train, seed=seed, matched_prob=1.0)
    # Test set: evaluate across all 4 (content_lang, ctrl_lang) cells.
    # Build 200 examples with 50/50 matched/mismatched.
    test_data = generate_dataset(n_test, seed=seed + 1, matched_prob=0.5)

    typed_model = TypedGatedModel()
    untyped_model = UntypedModel()

    train_model(typed_model, train_data, is_typed=True,
                n_epochs=n_epochs, batch_size=batch_size, lr=lr,
                seed=seed, device=device, aux_weight=aux_weight)
    train_model(untyped_model, train_data, is_typed=False,
                n_epochs=n_epochs, batch_size=batch_size, lr=lr,
                seed=seed, device=device)

    typed_acc = evaluate(typed_model, test_data, is_typed=True, device=device)
    untyped_acc = evaluate(untyped_model, test_data, is_typed=False,
                           device=device)

    # Merge accuracies: (model, in_lang, ctrl_lang) -> float
    accuracies: dict[tuple[str, int, int], float] = {}
    for cell, acc in typed_acc.items():
        accuracies[("typed_gated", cell[0], cell[1])] = acc
    for cell, acc in untyped_acc.items():
        accuracies[("untyped", cell[0], cell[1])] = acc

    # Ensure all 4 cells present for both models (fill missing with 0.0)
    for model in ("typed_gated", "untyped"):
        for in_lang in (0, 1):
            for ctrl_lang in (0, 1):
                accuracies.setdefault((model, in_lang, ctrl_lang), 0.0)

    return ExperimentReport(
        seed=seed,
        n_train=n_train,
        n_test=n_test,
        n_epochs=n_epochs,
        accuracies=accuracies,
    )
