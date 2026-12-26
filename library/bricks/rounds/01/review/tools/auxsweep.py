"""Run C0's experiment at seed 0 and sweep the gate's auxiliary-loss weight.

Usage, from rounds/01:
    python3 -I -B review/tools/auxsweep.py bricks review/runs/report.json review/runs/aux-sweep.json

1. Seed 0 at the experiment's stated settings: prints the eight accuracy cells
   and saves the full result to the second argument (report.json).
2. The sweep: aux weight 0.2, 1.0 (the handoff's suggestions) and 5.0 (added by
   the reviewer), seeds 0-4. For each run it records all four cells
   (in, ctrl) for both models, to the third argument (aux-sweep.json), keyed
   "<aux weight>/<seed>" -> {model: {"in,ctrl": accuracy}}.
"""
import json, sys, pathlib
B = pathlib.Path(sys.argv[1])
for b in ("tokens", "embeddings", "typed_attention", "control_gate", "experiment"):
    sys.path.insert(0, str(B / b / "src"))
from experiment import run_experiment
r = run_experiment(seed=0, n_train=800, n_test=200, n_epochs=30)
for cell, acc in sorted(r.accuracy_by_cell().items()):
    print(f'{cell[0]:12s} in={cell[1]} ctrl={cell[2]}  acc={acc:.3f}')
r.save(sys.argv[2])
CELLS = ((0, 0), (0, 1), (1, 0), (1, 1))
out = {}
for aw in (0.2, 1.0, 5.0):
    for s in range(5):
        r = run_experiment(seed=s, aux_weight=aw)
        out[f"{aw}/{s}"] = {m: {f"{a},{c}": round(r.accuracy(m, a, c), 3) for a, c in CELLS}
                            for m in ("typed_gated", "untyped")}
pathlib.Path(sys.argv[3]).write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out))
