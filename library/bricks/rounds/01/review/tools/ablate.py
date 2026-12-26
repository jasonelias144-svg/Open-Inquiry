"""Ablations for DeepSeek's C0 claim (014-13, Brick 5). Run with python -I -B.

Conditions per seed:
  stock      : DeepSeek's run_experiment as written (train 100% matched)
  aux0       : typed model with aux_weight=0 (no gate supervision)
  nofirewall : typed model, same gate+bias+aux, but attention sees no control kind
               (i.e. the untyped attention plus the same supervised gate and bias)
  mixed      : both models trained with 50% mismatched examples
Also records the gate's top-1 accuracy at predicting ctrl_lang on the test set.
"""
import json, sys, pathlib
B = pathlib.Path(sys.argv[1])
for brick in ("tokens", "embeddings", "typed_attention", "control_gate", "experiment"):
    sys.path.insert(0, str(B / brick / "src"))
import torch
from experiment import run_experiment
from experiment.data import generate_dataset, SCHEMA_FOR_LANG
from experiment.models import TypedGatedModel, UntypedModel
from experiment.trainer import train_model, evaluate
from control_gate import extract_control_state


class NoFirewallTyped(TypedGatedModel):
    def forward_with_aux(self, ids, kind):
        T = ids.shape[1]
        x = self.embed(ids)
        h = self.attn(x, ["content"] * T, self.default_schema)  # no typed mask
        h = self.ln1(h + x)
        ctrl_state = extract_control_state(h, kind)
        g = self.gate(ctrl_state)
        lb = self.lang_bias[g.selected_indices[:, 0]]
        h2 = self.ln2(self.ffn(h) + h)
        return self.W_out(h2) + lb.unsqueeze(1), g.scores


@torch.no_grad()
def gate_acc(model, examples):
    model.eval(); ok = 0
    for e in examples:
        ids = torch.tensor([e.input_ids], dtype=torch.long)
        _, scores = model.forward_with_aux(ids, list(e.kind))
        ok += int(scores.argmax(-1).item() == SCHEMA_FOR_LANG[e.ctrl_lang])
    return ok / len(examples)


def cells(acc):
    return {f"{a}{b}": round(v, 3) for (a, b), v in sorted(acc.items())}


def one(seed, train_matched, model_cls, typed, aux=0.5):
    torch.manual_seed(seed)
    tr = generate_dataset(800, seed=seed, matched_prob=train_matched)
    te = generate_dataset(200, seed=seed + 1, matched_prob=0.5)
    m = model_cls()
    kw = dict(is_typed=typed, n_epochs=30, batch_size=32, lr=1e-3, seed=seed, device="cpu")
    if typed:
        kw["aux_weight"] = aux
    train_model(m, tr, **kw)
    out = {"cells": cells(evaluate(m, te, is_typed=typed, device="cpu"))}
    if typed:
        out["gate_acc"] = round(gate_acc(m, te), 3)
    return out


res = {}
for seed in range(5):
    r = run_experiment(seed=seed)
    res[f"stock/{seed}"] = {k: {f"{a}{b}": round(r.accuracy(k, a, b), 3) for a in (0, 1) for b in (0, 1)}
                            for k in ("typed_gated", "untyped")}
    res[f"aux0/{seed}"] = one(seed, 1.0, TypedGatedModel, True, aux=0.0)
    res[f"typed_gate_check/{seed}"] = one(seed, 1.0, TypedGatedModel, True)
    res[f"nofirewall/{seed}"] = one(seed, 1.0, NoFirewallTyped, True)
    res[f"mixed_typed/{seed}"] = one(seed, 0.5, TypedGatedModel, True)
    res[f"mixed_untyped/{seed}"] = one(seed, 0.5, UntypedModel, False)
    print(seed, json.dumps({k: v for k, v in res.items() if k.endswith(f"/{seed}")}), flush=True)
json.dump(res, open(sys.argv[2], "w"), indent=1)
