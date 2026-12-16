# Synthetic conversation exercises

The fixture checks use only the assembled laboratory. From its root run the following commands.

```sh
export PYTHONPATH="$PWD"
cd experiments/commons_specialist
python -B -m unittest
python training_data.py --recipe smoke --split fit
python training_data.py --recipe evidence --split validation
```

All 22 training and validation examples are fictional, authored by Codex. No participant dialogue supplies a target. The first plan fits three rows. The second fits nineteen. Both validate on the same three reserved training examples. The development set includes only synthetic exercises, with original study inputs and restricted evaluation families excluded. The anonymized invitation scenarios in `invite/` can be read as standalone exercises about when a directory lookup would help.

## Optional model procedure

The original recipe used Python 3.12, CPU PyTorch 2.8.0, Transformers 4.56.2, PEFT 0.17.1 and the [pinned SmolLM2-1.7B-Instruct checkpoint](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct/tree/31b70e2e869a7173562077fd711b654946d38674). Supply a local copy and set `BASE` to its directory. The loader checks the weights and tokenizer files before running. The following procedures were preserved for independent experiments. They require additional dependencies, memory and time and were not run for this export.

```sh
python -m pip install torch==2.8.0 transformers==4.56.2 peft==0.17.1
python fit_smoke.py fit "$BASE" results/adapter-smoke --recipe smoke
python fit_smoke.py verify "$BASE" results/adapter-smoke
python fit_smoke.py fit "$BASE" results/adapter-evidence --recipe evidence
python fit_smoke.py verify "$BASE" results/adapter-evidence
python transfer_trial.py generate results/transfer --parent-dir "$BASE"
python transfer_trial.py choices results/transfer --parent-dir "$BASE"
python transfer_trial.py ballot results/transfer
python floor_learning.py fit "$BASE"
for lane in parent previous new; do python floor_learning.py "$lane" "$BASE"; done
python floor_seat.py fit "$BASE"
python floor_seat.py demo "$BASE"
python floor_seat.py revisit "$BASE"
python floor_report.py visits
python deferred_trial.py fit --parent-dir "$BASE"
for lane in ordinary parent-transcript parent-reminder adapter-reminder learned; do
  python deferred_trial.py "$lane" --parent-dir "$BASE"
done
python deferred_trial.py blind
```

Read the [transfer](transfer/PROTOCOL.md), [evidence and turn-taking](floor/PROTOCOL.md), [delayed request](deferred/PROTOCOL.md) and [extended readout](deferred/LEARNED-FLOOR.md) protocols before scoring. The ballot commands require independent review for the subsequent recount step. Keep generated data local. A fresh fit records its own hashes and probes, and verification compares against that fit.
