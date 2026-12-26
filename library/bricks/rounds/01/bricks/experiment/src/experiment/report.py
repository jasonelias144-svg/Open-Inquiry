"""ExperimentReport: JSON-serializable container for C0 results."""
import json
from dataclasses import dataclass, asdict, field
from pathlib import Path


@dataclass(frozen=True)
class ExperimentReport:
    seed: int
    n_train: int
    n_test: int
    n_epochs: int
    # {(model_name, in_lang, ctrl_lang): accuracy}
    accuracies: dict[tuple[str, int, int], float]

    def accuracy_by_cell(self) -> dict[tuple[str, int, int], float]:
        return dict(self.accuracies)

    def accuracy(self, model: str, in_lang: int, ctrl_lang: int) -> float:
        return self.accuracies[(model, in_lang, ctrl_lang)]

    def save(self, path: str | Path) -> None:
        # JSON keys must be strings, so serialize the tuple as "model|in|ctrl"
        serial = {
            "seed": self.seed,
            "n_train": self.n_train,
            "n_test": self.n_test,
            "n_epochs": self.n_epochs,
            "accuracies": {
                f"{m}|{i}|{c}": acc
                for (m, i, c), acc in self.accuracies.items()
            },
        }
        Path(path).write_text(json.dumps(serial, indent=2))

    @classmethod
    def load(cls, path: str | Path) -> "ExperimentReport":
        data = json.loads(Path(path).read_text())
        accs = {}
        for k, v in data["accuracies"].items():
            m, i, c = k.split("|")
            accs[(m, int(i), int(c))] = float(v)
        return cls(
            seed=data["seed"],
            n_train=data["n_train"],
            n_test=data["n_test"],
            n_epochs=data["n_epochs"],
            accuracies=accs,
        )
