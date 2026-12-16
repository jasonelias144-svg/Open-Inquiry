"""Fit and evaluate a local Commons preference adapter and separate turn readout."""

import argparse
import tempfile
from pathlib import Path

import torch
import torch.nn.functional as F
from bench import ROOT, prompt, read, save
from fit_smoke import PARENT, REV, file_sha, load_parent
from peft import PeftModel
from transfer_trial import ADAPTERS, decode, store

DATA = ROOT / "floor"
PREVIOUS = ADAPTERS["second"]
NEW = ROOT / "results/adapter-observation"
RESULT = ROOT / "results/observation-floor"
FILES = ("adapter_config.json", "adapter_model.safetensors")


def fixtures(filename, directory=DATA):
    rows = read(directory / filename)
    registry = read(ROOT / "families.json")
    split = "training-reserve" if filename.startswith("train-") else "development"
    if any(registry[r["family"]]["split"] != split for r in rows) or len(
        {r["id"] for r in rows}
    ) != len(rows):
        raise ValueError(f"Invalid families or identifiers in {filename}")
    return rows


def inputs(name):
    rows = []
    for pair in fixtures(name):
        if len(set(pair["observations"])) != 2 or len(set(pair["continuations"])) != 2:
            raise ValueError(
                "A pair needs two observations and two independent replies"
            )
        for side, observation in enumerate(pair["observations"]):
            case = {
                "topic": pair["topic"],
                "history": [
                    {"speaker": "Member", "text": observation},
                    {"speaker": "Visitor", "text": pair["question"]},
                ],
            }
            rows.append(
                {
                    "id": f"{pair['id']}-{side}",
                    "family": pair["family"],
                    "side": side,
                    "case": case,
                    "continuations": pair["continuations"],
                }
            )
    return rows


def load_adapter(base, path, train=False):
    receipt = read(path / "receipt.json")
    if {f: file_sha(path / f) for f in FILES} != receipt["adapter_files"]:
        raise ValueError(f"Adapter digest mismatch at {path}")
    return PeftModel.from_pretrained(base, path, is_trainable=train)


def tokenize_pair(tok, row):
    messages = [{"role": "user", "content": prompt(row["case"])}]
    prefix = tok.apply_chat_template(
        messages, tokenize=True, add_generation_prompt=True
    )
    seq = [
        tok.apply_chat_template(
            messages + [{"role": "assistant", "content": text}], tokenize=True
        )
        for text in row["continuations"]
    ]
    width = max(map(len, seq))
    ids = torch.full((2, width), tok.eos_token_id, dtype=torch.long)
    attention = torch.zeros_like(ids)
    targets = torch.zeros((2, width - 1), dtype=torch.bool)
    for i, tokens in enumerate(seq):
        if tokens[: len(prefix)] != prefix or len(tokens) <= len(prefix):
            raise ValueError("Assistant boundary mismatch")
        ids[i, : len(tokens)] = torch.tensor(tokens)
        attention[i, : len(tokens)] = 1
        targets[i, len(prefix) - 1 : len(tokens) - 1] = True
    return ids, attention, targets


def log_scores(model, encoded):
    ids, mask, targets = encoded
    logits = (
        model(input_ids=ids, attention_mask=mask, use_cache=False)
        .logits[:, :-1]
        .float()
    )
    ll = logits.log_softmax(-1).gather(-1, ids[:, 1:, None]).squeeze(-1)
    return (ll * targets).sum(-1) / targets.sum(-1)


def take_scores(model, encoded):
    model.eval()
    with torch.inference_mode():
        return torch.stack([log_scores(model, item) for item in encoded])


def fit(parent_dir, out):
    if out.exists():
        raise FileExistsError(out)
    base, tok = load_parent(parent_dir)
    model = load_adapter(base, PREVIOUS, train=True)
    rows = inputs("train-evidence.json")
    encoded = [tokenize_pair(tok, row) for row in rows]
    reference = take_scores(model, encoded).tolist()
    params = [p for p in model.parameters() if p.requires_grad]
    if any(p.requires_grad and "lora_" not in k for k, p in model.named_parameters()):
        raise ValueError("Only the adapter may change")
    opt = torch.optim.AdamW(params, lr=0.001, weight_decay=0)
    steps = []
    # Alternate which fork comes first for each successive family and pass.
    for epoch in range(3):
        model.train()
        for i in range(len(rows)):
            idx = i ^ ((i // 2 + epoch) % 2)
            chosen = rows[idx]["side"]
            scores = log_scores(model, encoded[idx])
            margin = scores[chosen] - scores[1 - chosen]
            ref = reference[idx][chosen] - reference[idx][1 - chosen]
            loss = -scores[chosen] + F.softplus(-4 * (margin - ref))
            if not torch.isfinite(loss):
                raise ValueError("Nonfinite fit loss")
            opt.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(params, 1.0)
            opt.step()
            steps.append({"id": rows[idx]["id"], "loss": loss.item()})
        print(f"Finished pass {epoch + 1}, {len(steps)} updates", flush=True)
    after = take_scores(model, encoded).tolist()
    with model.disable_adapter():
        disabled = take_scores(model, encoded[:2]).tolist()
    model.peft_config["default"].base_model_name_or_path = PARENT
    model.peft_config["default"].revision = REV
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        stage = Path(tmp) / "weights"
        model.save_pretrained(
            stage, safe_serialization=True, save_embedding_layers=False
        )
        (stage / "README.md").unlink(missing_ok=True)
        save(
            stage / "receipt.json",
            {
                "parent": PARENT,
                "revision": REV,
                "initial_adapter": read(PREVIOUS / "receipt.json")["adapter_files"],
                "training_sha256": file_sha(DATA / "train-evidence.json"),
                "trainable_parameters": sum(p.numel() for p in params),
                "epochs": 3,
                "learning_rate": 0.001,
                "beta": 4,
                "seed": 1975,
                "optimizer": "AdamW",
                "max_grad_norm": 1,
                "weight_decay": 0,
                "versions": read(PREVIOUS / "receipt.json")["versions"],
                "rows": [r["id"] for r in rows],
                "before": reference,
                "after": after,
                "disabled_check": disabled,
                "steps": steps,
                "adapter_files": {f: file_sha(stage / f) for f in FILES},
            },
        )
        stage.rename(out)


def evaluate(parent_dir, lane, dest):
    base, tok = load_parent(parent_dir)
    model = (
        base
        if lane == "parent"
        else load_adapter(base, PREVIOUS if lane == "previous" else NEW)
    )
    model.eval()
    if lane == "new":
        receipt = read(NEW / "receipt.json")
        if file_sha(DATA / "train-evidence.json") != receipt["training_sha256"]:
            raise ValueError("Training data changed")
        probes = [tokenize_pair(tok, r) for r in inputs("train-evidence.json")]
        if take_scores(model, probes).tolist() != receipt["after"]:
            raise ValueError("Reload differs from saved fit")
        with model.disable_adapter():
            off = take_scores(model, probes[:2]).tolist()
        if off != receipt["disabled_check"]:
            raise ValueError("Reloaded parent differs")
    rows = inputs("test-evidence.json")
    texts = [prompt(row["case"]) for row in rows]
    replies = decode(model, tok, texts)
    scores = take_scores(model, [tokenize_pair(tok, r) for r in rows]).tolist()
    for r, s, reply in zip(rows, scores, replies):
        reply.update(id=r["id"], side=r["side"], scores=s)
    dest.mkdir(parents=True, exist_ok=True)
    store(
        dest / (lane + ".json"),
        {
            "lane": lane,
            "test_sha256": file_sha(DATA / "test-evidence.json"),
            "weights_sha256": file_sha(parent_dir / "model.safetensors")
            if lane == "parent"
            else read((NEW if lane == "new" else PREVIOUS) / "receipt.json")[
                "adapter_files"
            ]["adapter_model.safetensors"],
            "rows": replies,
        },
    )
    print(f"{lane}: eight free replies and eight whole-reply comparisons", flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=("fit", "parent", "previous", "new"))
    p.add_argument("parent_dir", type=Path)
    p.add_argument("--out", type=Path, help="Destination for a fresh fit or evaluation")
    args = p.parse_args()
    if args.action == "fit":
        fit(args.parent_dir, args.out or NEW)
    else:
        evaluate(args.parent_dir, args.action, args.out or RESULT)
