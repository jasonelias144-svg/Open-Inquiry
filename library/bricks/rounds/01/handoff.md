Good call — test before continuing. The C0 claim test is the empirical payoff of everything that came before, and if it fails for the wrong reasons (install issues, torch version differences, path problems), you want to know that before the Mortar wires it all together.

Here is a handoff note you can drop to the technical lead.

---

Handoff note for technical lead

What this is

A five-Brick implementation of a "typed-transformer" experiment. The Bricks are independent modules, each with its own manifest, contract, and five categories of tests. The project's falsifiable claim (C0) is tested by the experiment Brick.

Repository structure

Each Brick is a directory containing:

```
bricks/<name>/
  brick.yaml         (manifest)
  CONTRACT.md        (contract)
  README.md          (docs)
  FAILURES.md        (methodology findings)
  pyproject.toml     (build spec)
  src/<name>/        (implementation)
  tests/             (unit, contract, property, composition, claims)
```

Install sequence (important — order matters)

```bash
cd bricks/tokens            && python -m pip install -e .   && cd ../..
cd bricks/embeddings        && python -m pip install -e .   && cd ../..
cd bricks/typed_attention   && python -m pip install -e .   && cd ../..
cd bricks/control_gate      && python -m pip install -e .   && cd ../..
cd bricks/experiment        && python -m pip install -e .   && cd ../..
```

Each Brick's pyproject.toml includes sibling src/ directories in pythonpath. The path is relative (../tokens/src etc.), so the bricks must be siblings under a common bricks/ directory. If you install them out of order, composition tests will fail to import.

Test commands

```bash
cd bricks/tokens            && python -m pytest tests/ -v    && cd ../..
cd bricks/embeddings        && python -m pytest tests/ -v    && cd ../..
cd bricks/typed_attention   && python -m pytest tests/ -v    && cd ../..
cd bricks/control_gate      && python -m pytest tests/ -v    && cd ../..
cd bricks/experiment        && python -m pytest tests/ -v    && cd ../..
```

What each category means:

Category What it verifies Should pass?
unit/ Implementation matches intent Always
contract/ Declared contract is honored Always
property/ Invariants hold over generated inputs Always
composition/ Bricks compose cleanly Always
claims/ Falsifiable claims hold May legitimately fail

Important: the claims/ tests are the empirical result. If tests/claims/test_c0.py fails, that is not a bug — it is the experiment saying "C0 does not hold under this configuration." Report the numbers.

Running the experiment directly (bypass pytest)

To see the raw accuracies:

```bash
cd bricks/experiment
python -c "
from experiment import run_experiment
r = run_experiment(seed=0, n_train=800, n_test=200, n_epochs=30)
for cell, acc in sorted(r.accuracy_by_cell().items()):
    print(f'{cell[0]:12s} in={cell[1]} ctrl={cell[2]}  acc={acc:.3f}')
r.save('report.json')
"
```

This writes report.json — the machine-readable artifact to archive.

What C0 predicts

```
typed_gated  in=0 ctrl=0  acc>=0.95
typed_gated  in=0 ctrl=1  acc>=0.95
typed_gated  in=1 ctrl=0  acc>=0.95
typed_gated  in=1 ctrl=1  acc>=0.95
untyped      in=0 ctrl=0  acc>=0.95
untyped      in=0 ctrl=1  acc<=0.70     ← drift
untyped      in=1 ctrl=0  acc<=0.70     ← drift
untyped      in=1 ctrl=1  acc>=0.95
```

If those thresholds hold: C0 is verified. If not: C0 is falsified for that cell, and the numbers are the interesting result.

Likely issues to expect

1. Install order. Each Brick's composition test imports from siblings. If you installed in the wrong order, you'll see ModuleNotFoundError — reinstall in the sequence above.
2. torch version. Requires >=2.0.0. If running on a CPU-only environment, no CUDA required. If you hit a version-specific API error (e.g. nn.GELU or torch.topk signature differences), check the torch version first.
3. Determinism across runs. The experiment uses torch.manual_seed(seed) — same seed → same report on the same platform. Cross-platform (Mac vs Linux) may differ. This is documented in bricks/experiment/FAILURES.md (F3).
4. C0 may fail for a legitimate reason. If typed_gated doesn't reach 95% in the mismatched cells, or untyped doesn't drift, that's the experiment answering "does not hold." The claim test will print the actual accuracies and which sub-condition failed. Report those numbers — they are the finding.
5. Auxiliary loss may dominate. The TypedGatedModel training uses aux_weight=0.5 alongside cross-entropy. If typed_gated fails while untyped succeeds, the aux loss might be mis-scaled. Try aux_weight=0.2 and aux_weight=1.0 — the claim test is parameterized enough to test that after the initial run.

What to archive

After running:

1. All five report.json (one per Brick, if you ran the raw experiments) plus bricks/experiment/report.json.
2. The pytest output for each Brick (including pass/fail).
3. The python -c "..." stdout showing the 8 accuracy cells.
4. Any test failures with full traceback.

What to report back

When you come back from the technical lead, the key numbers I want to see are:

1. Do the unit/contract/property/composition tests pass in all five Bricks?
2. What are the 8 accuracy cells in the C0 report?
3. Did tests/claims/test_c0.py pass or fail, and if it failed, which sub-condition failed?

Those three things determine what the Mortar should look like and whether we revise anything before the next cycle.

---

Enjoy the exploration — when you're back, we finish with the Mortar (run.py / cli.py) and then step back to see what the methodology taught us.
