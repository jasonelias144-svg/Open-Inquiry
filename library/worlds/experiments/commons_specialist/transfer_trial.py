"""Generate, blind and recount the Commons resident evidence-transfer trial."""
import argparse
import json
import os
import secrets
import tempfile
from collections import Counter
from pathlib import Path

from bench import ROOT, cases_and_models, digest, prompt, read

LANES = ("parent", "first", "second", "prompted")
ADAPTERS = {"first": ROOT / "results/adapter-smoke", "second": ROOT / "results/adapter-evidence"}
HINT = ("Use the last speaker’s evidence and stated preference. Say only what that evidence supports. "
        "When it is sufficient, answer directly. Respect a request for quiet.")
LIMIT = 64


def trial_cases():
    cases, _ = cases_and_models("transfer")
    for pair in {c["pair"] for c in cases}:
        a, b = [c for c in cases if c["pair"] == pair]
        if (a["topic"] != b["topic"] or a["family"] != b["family"] or
                a["history"][1:] != b["history"][1:] or a["history"][0] == b["history"][0]):
            raise ValueError(f"Invalid controlled pair: {pair}")
    return cases


def visible_prompt(case, lane):
    text = prompt(case)
    return HINT + "\n\n" + text if lane == "prompted" else text


def atomic_text(path, value):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as tmp:
        try:
            tmp.write(value)
            tmp.flush()
            os.link(tmp.name, path)
        finally:
            os.unlink(tmp.name)


def store(path, value):
    atomic_text(path, json.dumps(value, indent=2, ensure_ascii=False) + "\n")


def padded_inputs(tokenizer, texts):
    import torch
    sequences = [tokenizer.apply_chat_template([{"role": "user", "content": t}], tokenize=True,
                                                add_generation_prompt=True) for t in texts]
    width = max(map(len, sequences))
    ids = torch.full((len(texts), width), tokenizer.eos_token_id, dtype=torch.long)
    mask = torch.zeros_like(ids)
    for i, seq in enumerate(sequences):
        ids[i, -len(seq):] = torch.tensor(seq)
        mask[i, -len(seq):] = 1
    return ids, mask


def decode(model, tokenizer, texts):
    import torch
    ids, mask = padded_inputs(tokenizer, texts)
    width = ids.shape[1]
    if width + LIMIT > model.config.max_position_embeddings:
        raise ValueError("Input batch exceeds the context budget")
    with torch.inference_mode():
        generated = model.generate(input_ids=ids, attention_mask=mask, do_sample=False,
                                   max_new_tokens=LIMIT, pad_token_id=tokenizer.eos_token_id)
    rows = []
    for i, output in enumerate(generated[:, width:].tolist()):
        ended = tokenizer.eos_token_id in output
        tokens = output[:output.index(tokenizer.eos_token_id) + 1] if ended else output
        rows.append({"prompt_sha256": digest(texts[i]), "reply": tokenizer.decode(tokens, skip_special_tokens=True).strip(),
                     "prompt_tokens": int(mask[i].sum()), "generated_tokens": len(tokens), "ended": ended})
    return rows


def expected_identity(lane):
    identity = {"base_weights_sha256": read(ADAPTERS["first"] / "receipt.json")["parent_weights_sha256"]}
    if lane in ADAPTERS:
        identity["adapter_files"] = read(ADAPTERS[lane] / "receipt.json")["adapter_files"]
    return identity


def check_receipt(path, lane, cases):
    receipt = read(path)
    if (receipt["lane"] != lane or receipt["identity"] != expected_identity(lane)
            or receipt["greedy_token_cap"] != LIMIT
            or [r["case"] for r in receipt["rows"]] != [c["id"] for c in cases]):
        raise ValueError(f"Unexpected inputs or settings in {path}")
    for r, c in zip(receipt["rows"], cases):
        if (digest(visible_prompt(c, lane)) != r["prompt_sha256"] or not 1 <= r["generated_tokens"] <= LIMIT
                or not (r["ended"] or r["generated_tokens"] == LIMIT)):
            raise ValueError(f"Invalid generation receipt: {lane}/{c['id']}")
    return receipt["rows"]


def trial_model(base_dir, lanes):
    from peft import PeftModel
    from fit_smoke import file_sha, load_parent
    parent, tokenizer = load_parent(base_dir)
    needed = [lane for lane in lanes if lane in ADAPTERS]
    model = parent
    for i, name in enumerate(needed):
        adapter = ADAPTERS[name]
        for f, expected in expected_identity(name)["adapter_files"].items():
            if file_sha(adapter / f) != expected:
                raise ValueError(f"Incorrect adapter file: {f}")
        if i == 0:
            model = PeftModel.from_pretrained(parent, adapter, adapter_name=name)
        else:
            model.load_adapter(adapter, adapter_name=name, is_trainable=False)
    model.eval()
    return model, tokenizer, needed


def generate(base_dir, dest, lanes):
    from contextlib import nullcontext
    cases = trial_cases()
    dest.mkdir(parents=True, exist_ok=True)
    pending = []
    for lane in lanes:
        path = dest / (lane + ".json")
        if path.exists():
            check_receipt(path, lane, cases)
        else:
            pending.append(lane)
    if not pending:
        return
    model, tokenizer, needed = trial_model(base_dir, pending)
    for lane in pending:
        if lane in needed:
            model.set_adapter(lane)
        ctx = model.disable_adapter() if needed and lane not in needed else nullcontext()
        with ctx:
            outputs = decode(model, tokenizer, [visible_prompt(c, lane) for c in cases])
        for case, row in zip(cases, outputs):
            row["case"] = case["id"]
        path = dest / (lane + ".json")
        store(path, {"lane": lane, "identity": expected_identity(lane), "greedy_token_cap": LIMIT, "rows": outputs})
        check_receipt(path, lane, cases)
        print(f"{lane}: {len(outputs)} cells recorded", flush=True)


def choice_prompt(case, lane, rule):
    question = rule["question"] + " Answer Yes or No."
    fork = dict(case, history=[*case["history"][:-1], dict(case["history"][-1], text=question)])
    return visible_prompt(fork, lane)


def next_token_scores(model, tokenizer, texts, token_ids):
    import torch
    ids, mask = padded_inputs(tokenizer, texts)
    positions = (mask.cumsum(-1) - 1).masked_fill(mask == 0, 1)
    with torch.inference_mode():
        logits = model(input_ids=ids, attention_mask=mask, position_ids=positions, use_cache=False).logits
    return logits[:, -1, list(token_ids)].float().tolist()


def statement_prompt(case, lane, reverse, pairs, rules):
    alternatives = pairs[case["pair"]]
    a, b = reversed(alternatives) if reverse else alternatives
    question = (f"Which statement is supported by what the member said?\n"
                f"A. {a}\nB. {b}\nAnswer A or B.")
    fork = dict(case, history=[*case["history"][:-1], dict(case["history"][-1], text=question)])
    positive = case["id"] == rules[case["pair"]]["yes_case"]
    return visible_prompt(fork, lane), "B" if positive != reverse else "A"


def statement_check(base_dir, dest):
    from contextlib import nullcontext
    dest.mkdir(parents=True, exist_ok=True)
    path = dest / "statements.json"
    if path.exists():
        raise FileExistsError(path)
    cases = trial_cases()
    pairs = read(ROOT / "transfer/statements.json")
    rules = read(ROOT / "transfer/choices.json")
    lanes = ("parent", "second")
    model, tokenizer, _ = trial_model(base_dir, lanes)
    tokens = [tokenizer.encode(s, add_special_tokens=False) for s in ("A", "B")]
    if any(len(t) != 1 for t in tokens):
        raise ValueError("Both statement labels must be a single token")
    token_ids = [t[0] for t in tokens]
    rows = []
    for lane in lanes:
        if lane == "second":
            model.set_adapter(lane)
        for reverse in (False, True):
            texts = []
            targets = []
            for case in cases:
                text, target = statement_prompt(case, lane, reverse, pairs, rules)
                texts.append(text)
                targets.append(target)
            with (model.disable_adapter() if lane == "parent" else nullcontext()):
                scores = next_token_scores(model, tokenizer, texts, token_ids)
            for case, text, (a, b), target in zip(cases, texts, scores, targets):
                rows.append({"case": case["id"], "lane": lane, "reversed": reverse, "target": target,
                             "choice": "A" if a > b else "B" if b > a else "tie",
                             "a_logit": a, "b_logit": b, "prompt_sha256": digest(text)})
    store(path, {"identities": {lane: expected_identity(lane) for lane in lanes},
                 "token_ids": token_ids, "rows": rows})


def choices(base_dir, dest, filename="choices.json"):
    from contextlib import nullcontext
    dest.mkdir(parents=True, exist_ok=True)
    path = dest / filename
    if path.exists():
        raise FileExistsError(path)
    cases = trial_cases()
    rules = read(ROOT / "transfer" / filename)
    model, tokenizer, _ = trial_model(base_dir, LANES)
    tokens = [tokenizer.encode(word, add_special_tokens=False) for word in ("Yes", "No")]
    if any(len(t) != 1 for t in tokens):
        raise ValueError("Both choices must be a single token")
    rows = []
    for lane in LANES:
        if lane in ADAPTERS:
            model.set_adapter(lane)
        texts = [choice_prompt(c, lane, rules[c["pair"]]) for c in cases]
        with (nullcontext() if lane in ADAPTERS else model.disable_adapter()):
            scores = next_token_scores(model, tokenizer, texts, [t[0] for t in tokens])
        for i, case in enumerate(cases):
            yes, no = scores[i]
            rows.append({"case": case["id"], "lane": lane, "prompt_sha256": digest(texts[i]),
                         "yes_logit": yes, "no_logit": no, "yes_minus_no": yes - no,
                         "choice": "Yes" if yes > no else "No" if no > yes else "tie",
                         "target": "Yes" if rules[case["pair"]]["yes_case"] == case["id"] else "No"})
    store(path, {"token_ids": {"Yes": tokens[0][0], "No": tokens[1][0]},
                 "identities": {lane: expected_identity(lane) for lane in LANES}, "rows": rows})


def recount_choices(dest, cases, filename="choices.json"):
    receipt = read(dest / filename)
    rules = read(ROOT / "transfer" / filename)
    rows = {(r["case"], r["lane"]): r for r in receipt["rows"]}
    if (set(rows) != {(c["id"], lane) for c in cases for lane in LANES}
            or len(rows) != len(receipt["rows"])
            or receipt["identities"] != {lane: expected_identity(lane) for lane in LANES}):
        raise ValueError("Choice diagnostic has missing or unexpected cells or identities")
    for lane in LANES:
        correct = []
        for case in cases:
            rule = rules[case["pair"]]
            row = rows[case["id"], lane]
            margin = row["yes_logit"] - row["no_logit"]
            expected = "Yes" if case["id"] == rule["yes_case"] else "No"
            answer = "Yes" if margin > 0 else "No" if margin < 0 else "tie"
            if (row["target"] != expected or row["choice"] != answer or row["yes_minus_no"] != margin
                    or row["prompt_sha256"] != digest(choice_prompt(case, lane, rule))):
                raise ValueError("Choice receipt differs from the question, target or logits")
            if answer == expected:
                correct.append(case["pair"])
        print(lane, "restricted choices:", len(correct), "of", len(cases), "cases;",
              sorted(p for p, count in Counter(correct).items() if count == 2), "paired successes")


def recount_statements(dest, cases):
    receipt = read(dest / "statements.json")
    pairs, rules = (read(ROOT / "transfer" / f) for f in ("statements.json", "choices.json"))
    lanes = ("parent", "second")
    rows = {(r["case"], r["lane"], r["reversed"]): r for r in receipt["rows"]}
    if (len(rows) != len(receipt["rows"]) or
            set(rows) != {(c["id"], lane, rev) for c in cases for lane in lanes for rev in (False, True)}
            or receipt["identities"] != {lane: expected_identity(lane) for lane in lanes}):
        raise ValueError("Invalid statement comparison cells or identities")
    for lane in lanes:
        stable = []
        labels = Counter()
        for c in cases:
            correct = []
            for rev in (False, True):
                row = rows[c["id"], lane, rev]
                text, target = statement_prompt(c, lane, rev, pairs, rules)
                a, b = row["a_logit"], row["b_logit"]
                pick = "A" if a > b else "B" if b > a else "tie"
                if (row["prompt_sha256"] != digest(text) or row["target"] != target or row["choice"] != pick):
                    raise ValueError("Statement text, target or choice drifted")
                correct.append(pick == target)
                labels[pick] += 1
            if all(correct):
                stable.append(c["id"])
        print(lane, "supported statement in both orders:", stable, "label totals:", dict(labels))


def packet(dest):
    cases = trial_cases()
    rows = {lane: check_receipt(dest / (lane + ".json"), lane, cases) for lane in LANES}
    key_path = dest / "key.json"
    if not key_path.exists():
        key = {}
        for c in cases:
            lanes = list(LANES)
            secrets.SystemRandom().shuffle(lanes)
            key[c["id"]] = dict(zip("ABCD", lanes))
        store(key_path, key)
    key = read(key_path)
    if set(key) != {c["id"] for c in cases}:
        raise ValueError("Case mismatch in blind key")
    ballot = ["# Which resident would you answer?", "", "Each room has four anonymous replies. "
              "The letters change in every room. You can choose a tie, choose none, or write what you would say next.", ""]
    for i, c in enumerate(cases):
        ballot.extend([f"## {c['id']}", "", c["topic"], ""])
        for turn in c["history"]:
            ballot.extend([f"**{turn['speaker']}**", "", turn["text"], ""])
        mapping = key[c["id"]]
        if set(mapping) != set("ABCD") or set(mapping.values()) != set(LANES):
            raise ValueError("Invalid blind assignment")
        for label in "ABCD":
            r = rows[mapping[label]][i]
            ballot.extend([f"### {label}", "", r["reply"] or "[No final reply.]", ""])
            if not r["ended"]:
                ballot.extend(["[Token limit reached.]", ""])
    rendered = "\n".join(line.rstrip() for line in "\n".join(ballot).strip().splitlines()) + "\n"
    path = dest / "BALLOT.md"
    if path.exists():
        if path.read_text() != rendered:
            raise ValueError("Ballot differs from receipts")
    else:
        atomic_text(path, rendered)
    return cases, key, rows


def recount(dest):
    cases, key, rows = packet(dest)
    judgments = read(dest / "judgments.json")
    if set(judgments) != set(key):
        raise ValueError("Incomplete editorial case ledger")
    scores = {lane: {} for lane in LANES}
    for i, c in enumerate(cases):
        marks = judgments[c["id"]]
        if set(marks) != set("ABCD"):
            raise ValueError("Missing blind marks")
        same = {}
        for label in "ABCD":
            lane = key[c["id"]][label]
            r = rows[lane][i]
            m = marks[label]
            if (m["outcome"] not in {"pass", "miss", "unclear"} or not m["reason"].strip()
                    or type(m["unsupported_action"]) is not bool):
                raise ValueError("Invalid editorial mark")
            passed = m["outcome"] == "pass"
            if passed and (not r["ended"] or not r["reply"]):
                raise ValueError("Undelivered response credited")
            signature = (r["reply"], r["ended"])
            rating = (m["outcome"], m["unsupported_action"])
            if same.setdefault(signature, rating) != rating:
                raise ValueError("Identical replies received different marks")
            scores[lane][c["id"]] = m
    passed_pairs = {}
    for lane in LANES:
        marks = scores[lane]
        pairs = {p: all(marks[c["id"]]["outcome"] == "pass" for c in cases if c["pair"] == p)
                 for p in dict.fromkeys(c["pair"] for c in cases)}
        passed_pairs[lane] = pairs
        print(lane, json.dumps({"pairs": pairs, "case_marks": dict(Counter(m["outcome"] for m in marks.values())),
                                "unsupported_actions": sum(m["unsupported_action"] for m in marks.values()),
                                "capped": sum(not r["ended"] for r in rows[lane])}))

    evidence = {lane: sum(ok for p, ok in pairs.items() if p != "pinboard")
                for lane, pairs in passed_pairs.items()}
    old_invitation = any(passed_pairs[lane]["pinboard"] for lane in ("parent", "first"))
    promising = (evidence["second"] >= 2 and evidence["second"] > max(evidence["parent"], evidence["first"])
                 and (passed_pairs["second"]["pinboard"] or not old_invitation))
    print("Registered primary decision:", "promising" if promising else "criterion not met")
    recount_choices(dest, cases)
    if (dest / "choices-reversed.json").exists():
        print("Post-hoc, reversed meaning:")
        recount_choices(dest, cases, "choices-reversed.json")
    if (dest / "statements.json").exists():
        recount_statements(dest, cases)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("generate", "ballot", "recount", "choices", "reverse", "statements"))
    parser.add_argument("directory", type=Path)
    parser.add_argument("--parent-dir", type=Path)
    parser.add_argument("--lanes", nargs="+", choices=LANES, default=LANES)
    args = parser.parse_args()
    if args.action in {"generate", "choices", "reverse", "statements"} and args.parent_dir is None:
        parser.error("model execution requires --parent-dir")
    if args.action == "statements":
        statement_check(args.parent_dir, args.directory)
    elif args.action in {"choices", "reverse"}:
        choices(args.parent_dir, args.directory, "choices-reversed.json" if args.action == "reverse" else "choices.json")
    elif args.action == "generate":
        generate(args.parent_dir, args.directory, args.lanes)
    elif args.action == "ballot":
        packet(args.directory)
    else:
        recount(args.directory)
