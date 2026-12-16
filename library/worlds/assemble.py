"""Combine the laboratory with verified source files from a local Open Worlds checkout."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
PACKAGES = (
    "commons", "experiments", "foley_house", "folded_post", "garden",
    "poetry", "shadow_foundry", "world_visits"
)
ALIASES = {
    "garden/world.py": "commons/originals/garden.py",
    "poetry/salon.py": "commons/originals/poetry.py",
    "shadow_foundry/optics.py": "commons/originals/optics.py",
}


def assemble(checkout, output):
    runtime = checkout / "wayfarer" / "runtime"
    pin = json.loads((ROOT / "runtime-lock.json").read_text())
    verified = {}
    for name, expected in pin["sha256"].items():
        data = (runtime / name).read_bytes()
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(f"Check {name} against Open Worlds {pin['revision']}")
        verified[name] = data
    output.mkdir(parents=True, exist_ok=False)
    for package in PACKAGES:
        shutil.copytree(ROOT / package, output / package,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "node_modules", "results", "bundle.js"))
    for name, source in {**{k: k for k in verified}, **ALIASES}.items():
        path = output / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as f:
            f.write(verified[source])
    for p in ("foley_house", "experiments", "experiments/repair_shops", "folded_post"):
        (output / p / "__init__.py").touch()
    print(f"Verified {len(verified)} files from {pin['revision']} and assembled {output}")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("checkout", type=Path, help="Local public Open Worlds checkout")
    cli.add_argument("output", type=Path, help="New directory outside the source tree")
    args = cli.parse_args()
    assemble(args.checkout, args.output)
