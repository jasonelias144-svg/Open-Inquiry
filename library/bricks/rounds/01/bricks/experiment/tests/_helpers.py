from experiment import generate_dataset, run_experiment


def small_report():
    """Run a very small experiment for fast tests."""
    return run_experiment(seed=0, n_train=200, n_test=80, n_epochs=5,
                          batch_size=32, lr=1e-3)
