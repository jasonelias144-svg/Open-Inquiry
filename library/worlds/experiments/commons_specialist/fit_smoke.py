"""Fit or independently reload the local engineering adapter on a local CPU."""
import argparse
import hashlib
import json
import os
import platform
import tempfile
from pathlib import Path

import peft
import torch
import transformers
from peft import LoraConfig, PeftModel, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer

from bench import ROOT, SUITES, digest, prompt, read, save
from training_data import fit_rows, prepare

PARENT = "HuggingFaceTB/SmolLM2-1.7B-Instruct"
REV = "31b70e2e869a7173562077fd711b654946d38674"
BASE_SHA = "f55217be716b6a997b97b9d8d7eb6fad02e00858f5010ec24f64603c3a98a0e8"
PARENT_BLOBS = {
    "config.json": "207e75b189e8d8b72a8966dddcce5502f653e5ba",
    "generation_config.json": "da6c4d71a43aa7e6f785bdbb28ea5025438a73fa",
    "merges.txt": "69503b13f727ba3812b6803e97442a6de05ef5eb",
    "special_tokens_map.json": "44719d2e365acac0637fd25a3acf46494ca45940",
    "tokenizer.json": "f922b1797f0c88e71addc8393787831f2477a4bd",
    "tokenizer_config.json": "8c7b22013909450429303ed10be4398bd63f5457",
    "vocab.json": "0ad5ecc2035b7031b88afb544ee95e2d49baa484"
}
SEED = 1975
EPOCHS = 2
LR = 0.0003


def file_sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def examples(tokenizer, recipe="smoke"):
    families = read(ROOT / "families.json")
    cases = [c for src in SUITES.values() for c in read(ROOT / src)]
    seeds = read(ROOT / "training/seeds.json")
    prepare(seeds, families, cases)
    items = []
    for split, s in fit_rows(seeds, read(ROOT / "training/fits.json")[recipe]):
        messages = prepare([s], families, cases)[0]["messages"]
        prefix = tokenizer.apply_chat_template(messages[:1], tokenize=True, add_generation_prompt=True)
        full = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=False)
        if full[:len(prefix)] != prefix or len(prefix) >= len(full):
            raise ValueError("Completion does not follow the chat-template prompt")
        ids = torch.tensor([full])
        labels = ids.clone()
        labels[:, :len(prefix)] = -100
        items.append(({"id": s["id"], "family": s["family"],
                       "split": split,
                       "prompt_tokens": len(prefix), "supervised_tokens": len(full)-len(prefix),
                       "tokens_sha256": digest(json.dumps(full))}, ids, labels))
    if not {i[0]["split"] for i in items} == {"fit", "validation"}:
        raise ValueError("Both fitting and reserved-family validation examples are required")
    return items


def probe(model, items):
    model.eval()
    with torch.inference_mode():
        return torch.stack([model(input_ids=ids[:, :meta["prompt_tokens"]], use_cache=False)
                            .logits[0, -1].float().clone() for meta, ids, _ in items])


def losses(model, items):
    model.eval()
    sums = {"fit": 0., "validation": 0.}
    counts = dict.fromkeys(sums, 0)
    with torch.inference_mode():
        for meta, ids, labels in items:
            loss = model(input_ids=ids, labels=labels, use_cache=False).loss.item()
            k = meta["split"]
            n = meta["supervised_tokens"]
            sums[k] += n * loss
            counts[k] += n
    return {k: sums[k] / counts[k] for k in sums}


class ContextLimitError(ValueError):
    """A complete turn would exceed the model's context window."""


def reply_to(model, tokenizer, text):
    ids = tokenizer.apply_chat_template([{"role": "user", "content": text}],
                                        add_generation_prompt=True, return_tensors="pt")
    if ids.shape[1] + 64 > model.config.max_position_embeddings:
        raise ContextLimitError("Room transcript exceeds the model context")
    with torch.inference_mode():
        sequence = model.generate(input_ids=ids, attention_mask=torch.ones_like(ids), max_new_tokens=64,
                                  do_sample=False, pad_token_id=tokenizer.eos_token_id)
    new = sequence[0, ids.shape[1]:]
    return {"prompt_sha256": digest(text), "reply": tokenizer.decode(new, skip_special_tokens=True).strip(),
            "generated_tokens": len(new), "ended": int(new[-1]) == tokenizer.eos_token_id}


def load_parent(base_dir):
    if file_sha(base_dir / "model.safetensors") != BASE_SHA:
        raise ValueError("Unexpected parent checkpoint")
    for name, expected in PARENT_BLOBS.items():
        data = (base_dir / name).read_bytes()
        if hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() != expected:
            raise ValueError(f"Unexpected parent file: {name}")
    torch.set_num_threads(2)
    torch.set_num_interop_threads(1)
    torch.manual_seed(SEED)
    torch.use_deterministic_algorithms(True)
    tokenizer = AutoTokenizer.from_pretrained(base_dir, local_files_only=True)
    parent = AutoModelForCausalLM.from_pretrained(base_dir, local_files_only=True, dtype=torch.bfloat16,
                                                  attn_implementation="eager")
    return parent, tokenizer


def main(base_dir, dest, action, room=None, recipe="smoke"):
    if action == "fit" and dest.exists():
        raise FileExistsError(dest)
    parent, tokenizer = load_parent(base_dir)
    if action == "reply":
        receipt = read(dest / "receipt.json")
        for name in ("adapter_config.json", "adapter_model.safetensors"):
            if file_sha(dest / name) != receipt["adapter_files"][name]:
                raise ValueError("Adapter file differs from the saved receipt")
        case = read(room)
        if (not isinstance(case.get("topic"), str) or not case["topic"].strip() or
                not isinstance(case.get("history"), list) or not case["history"] or
                any(not isinstance(t, dict) or any(not isinstance(t.get(k), str) or not t[k].strip()
                    for k in ("speaker", "text")) for t in case["history"])):
            raise ValueError("Supply a topic and at least one turn with a speaker and text")
        model = PeftModel.from_pretrained(parent, dest, is_trainable=False).eval()
        print(json.dumps(reply_to(model, tokenizer, prompt(case)), ensure_ascii=False))
        return
    if action != "fit":
        recipe = read(dest / "receipt.json").get("recipe", "smoke")
    items = examples(tokenizer, recipe)
    base_probe = probe(parent, items)
    rows = [meta for meta, _, _ in items]
    def probe_sha(tensor):
        return hashlib.sha256(tensor.contiguous().numpy().tobytes()).hexdigest()

    if action != "fit":
        receipt = read(dest / "receipt.json")
        artifacts = {p: file_sha(dest / p) for p in ("adapter_config.json", "adapter_model.safetensors")}
        if (rows != receipt["examples"] or artifacts != receipt["adapter_files"] or
                probe_sha(base_probe) != receipt["parent_probe_sha256"]):
            raise ValueError("Inputs, adapter files or parent predictions changed")
        model = PeftModel.from_pretrained(parent, dest, is_trainable=False)
        if probe_sha(probe(model, items)) != receipt["adapted_probe_sha256"]:
            raise ValueError("Reloaded adapter predictions changed")
        with model.disable_adapter():
            if not torch.equal(probe(model, items), base_probe):
                raise ValueError("Disabling the adapter changed parent predictions")
        print(f"Fresh reload and parent restoration verified on {len(items)} full-vocabulary probes.")
        return

    before = losses(parent, items)
    config = LoraConfig(r=4, lora_alpha=8, lora_dropout=0, target_modules=["q_proj", "v_proj"],
                        layers_to_transform=[22, 23], layers_pattern="layers", task_type="CAUSAL_LM")
    model = get_peft_model(parent, config)
    trainable = [p for name,p in model.named_parameters() if p.requires_grad]
    if any("lora_" not in name for name,p in model.named_parameters() if p.requires_grad):
        raise ValueError("A base weight was marked trainable")
    if not torch.equal(base_probe, probe(model, items)):
        raise ValueError("New adapter differs from the initial parent")
    optimizer = torch.optim.AdamW(trainable, lr=LR, weight_decay=0)
    steps = []
    for _ in range(EPOCHS):
        model.train()
        for meta, ids, labels in items:
            if meta["split"] != "fit":
                continue
            optimizer.zero_grad(set_to_none=True)
            loss = model(input_ids=ids, labels=labels, use_cache=False).loss
            if not torch.isfinite(loss):
                raise ValueError("Nonfinite fit loss")
            loss.backward()
            torch.nn.utils.clip_grad_norm_(trainable, 1.0)
            optimizer.step()
            steps.append({"example": meta["id"], "loss": loss.item()})
            print(len(steps), meta["id"], round(loss.item(), 4), flush=True)
    after = losses(model, items)
    adapted = probe(model, items)
    if torch.equal(base_probe, adapted):
        raise ValueError("Adapter had no effect on the measured logits")
    with model.disable_adapter():
        if not torch.equal(base_probe, probe(model, items)):
            raise ValueError("Parent restoration failed")
    model.peft_config["default"].base_model_name_or_path = PARENT
    model.peft_config["default"].revision = REV
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        stage = Path(tmp) / 'adapter'
        model.save_pretrained(stage, safe_serialization=True, save_embedding_layers=False)
        (stage / 'README.md').unlink(missing_ok=True)
        receipt = {"recipe": recipe, "purpose": "engineering smoke fit" if recipe == "smoke" else "evidence transfer development fit", "parent": PARENT, "revision": REV,
                   "parent_weights_sha256": BASE_SHA, "device": "CPU, bfloat16 parent",
                   "versions": {"python": platform.python_version(), "torch": torch.__version__,
                                "transformers": transformers.__version__, "peft": peft.__version__},
                   "seed": SEED, "optimizer": "AdamW", "learning_rate": LR, "epochs": EPOCHS,
                   "weight_decay": 0, "max_grad_norm": 1, "batch_size": 1, "threads": 2,
                   "trainable_parameters": sum(p.numel() for p in trainable), "examples": rows,
                   "steps": steps, "before_mean_token_loss": before, "after_mean_token_loss": after,
                   "parent_probe_sha256": probe_sha(base_probe), "adapted_probe_sha256": probe_sha(adapted),
                   "adapter_files": {p: file_sha(stage / p) for p in ("adapter_config.json","adapter_model.safetensors")}}
        save(stage / 'receipt.json', receipt)
        os.rename(stage, dest)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=("fit", "verify", "reply"))
    cli.add_argument("parent_dir", type=Path)
    cli.add_argument("adapter_dir", type=Path)
    cli.add_argument("--room", type=Path, help="Local JSON with a topic and a speaker/text history")
    cli.add_argument("--recipe", choices=("smoke", "evidence"), help="Training set used for a new fit")
    args = cli.parse_args()
    if args.recipe and args.action != "fit":
        cli.error("--recipe is only valid for a new fit")
    if (args.action == "reply") != bool(args.room):
        cli.error("--room is required for reply and only applies to that action")
    main(args.parent_dir, args.adapter_dir, args.action, args.room, args.recipe or "smoke")
