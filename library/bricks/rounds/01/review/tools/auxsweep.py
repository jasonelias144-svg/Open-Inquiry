import json, sys, pathlib
B = pathlib.Path(sys.argv[1])
for b in ("tokens","embeddings","typed_attention","control_gate","experiment"):
    sys.path.insert(0, str(B / b / "src"))
from experiment import run_experiment
r = run_experiment(seed=0, n_train=800, n_test=200, n_epochs=30)
for cell, acc in sorted(r.accuracy_by_cell().items()):
    print(f'{cell[0]:12s} in={cell[1]} ctrl={cell[2]}  acc={acc:.3f}')
r.save(sys.argv[2])
out = {}
for aw in (0.2, 1.0, 5.0):
    for s in range(5):
        r = run_experiment(seed=s, aux_weight=aw)
        out[f"{aw}/{s}"] = [round(r.accuracy("typed_gated", a, c), 3) for a, c in ((0,1),(1,0))]
print(json.dumps(out))
