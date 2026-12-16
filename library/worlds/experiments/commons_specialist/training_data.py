"""Validate curated supervision or export the reviewed subset as training messages."""
import argparse
import json
from pathlib import Path

from bench import ROOT, SUITES, prompt, read


def prepare(seeds, families, cases):
    ids = {c["id"] for c in cases}
    eval_texts = {t["text"].strip().casefold() for c in cases for t in c["history"]}
    if len(ids) != len(cases):
        raise ValueError("Duplicate development identifier across suites")
    eval_texts.update(c["topic"].strip().casefold() for c in cases)
    seen_texts = set(eval_texts)
    reviewed = []
    for row in seeds:
        if row["id"] in ids:
            raise ValueError(f"Duplicate example {row['id']}")
        ids.add(row["id"])
        if families[row["family"]]["split"] != "training-reserve":
            raise ValueError(f"Family cannot be used for training: {row['family']}")
        if row["origin"] != "codex_original" or row["review"] not in {"pending", "accepted", "rejected"}:
            raise ValueError("Unrecognized origin or review status")
        if not row["history"] or not row["topic"].strip() or not row["reply"].strip():
            raise ValueError("Incomplete training exchange")
        if row["topic"].strip().casefold() in eval_texts:
            raise ValueError("Training topic copied from an evaluation case")
        for text in [t["text"] for t in row["history"]] + [row["reply"]]:
            normalized = text.strip().casefold()
            if not normalized or normalized in seen_texts:
                raise ValueError("Empty or duplicated training/evaluation text")
            seen_texts.add(normalized)
        if row["review"] == "accepted":
            reviewed.append({"messages": [{"role": "user", "content": prompt(row)},
                                          {"role": "assistant", "content": row["reply"]}]})
    return reviewed


def fit_rows(seeds, plan):
    by_id = {row["id"]: row for row in seeds}
    selected = []
    families = {}
    used = set()
    for split in ("fit", "validation"):
        if not plan[split]:
            raise ValueError(f"Empty {split} partition")
        for key in plan[split]:
            row = by_id[key]
            family = row["family"]
            if key in used or row["review"] != "accepted":
                raise ValueError(f"Duplicate or unaccepted example: {key}")
            if family in families and families[family] != split:
                raise ValueError(f"Family crosses fit and validation: {family}")
            families[family] = split
            used.add(key)
            selected.append((split, row))
    return selected


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--export", type=Path, help="Write accepted examples as JSON Lines to a new file")
    cli.add_argument("--recipe", choices=("smoke", "evidence"), help="Select a frozen fit registry")
    cli.add_argument("--split", choices=("fit", "validation"), help="Partition to export from the selected recipe")
    args = cli.parse_args()
    if bool(args.recipe) != bool(args.split):
        cli.error("--recipe and --split are used together")
    seeds = read(ROOT / "training/seeds.json")
    families = read(ROOT / "families.json")
    cases = [c for source in SUITES.values() for c in read(ROOT / source)]
    ready = prepare(seeds, families, cases)
    if args.recipe:
        selection = fit_rows(seeds, read(ROOT / "training/fits.json")[args.recipe])
        ready = prepare([s for split, s in selection if split == args.split], families, cases)
    print(f"{len(seeds)} examples validated; {len(ready)} selected for {args.split or 'the editorial pool'}.")
    if args.export:
        if not ready:
            cli.exit(1, "No accepted examples to export.\n")
        with args.export.open("x") as stream:
            for item in ready:
                print(json.dumps(item, ensure_ascii=False), file=stream)
