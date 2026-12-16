"""A local resident for the Listening Table, with a learned speak/yield decision."""

import argparse
import tempfile
from contextlib import nullcontext
from pathlib import Path
from uuid import uuid4

import torch
import torch.nn.functional as F
from bench import ROOT, digest, read, resident_prompt, save
from fit_smoke import BASE_SHA, ContextLimitError, file_sha, load_parent, reply_to
from floor_learning import DATA, NEW, RESULT, fixtures, load_adapter
from safetensors.torch import load_file, save_file
from transfer_trial import store as save_new

from world_visits import conversation as room
from world_visits.replay import replay, snapshot
from world_visits.store import Store

HEAD = ROOT / "results/floor-readout"


def features(base, tok, texts):
    seq = [tok.encode(t, add_special_tokens=False) for t in texts]
    if not seq or any(
        not s or len(s) > base.config.max_position_embeddings for s in seq
    ):
        raise ValueError("Missing or oversized visitor turn")
    ids = torch.full((len(seq), max(map(len, seq))), tok.eos_token_id, dtype=torch.long)
    mask = torch.zeros_like(ids)
    for i, s in enumerate(seq):
        ids[i, : len(s)] = torch.tensor(s)
        mask[i, : len(s)] = 1
    with torch.inference_mode():
        h = base.model(
            input_ids=ids, attention_mask=mask, use_cache=False
        ).last_hidden_state.float()
        return F.normalize(
            (h * mask[..., None]).sum(1) / mask.sum(1, keepdim=True), dim=1
        )


def fit_head(base, tok, *, out=HEAD, extra=None):
    if out.exists():
        raise FileExistsError(out)
    rows = fixtures("train-floor.json")
    x = features(base, tok, [r[k] for r in rows for k in ("pause", "invite")])
    additional = {}
    if extra:
        more = fixtures(extra.name, extra.parent)
        all_ids = [r["id"] for r in rows + more]
        if len(set(all_ids)) != len(all_ids):
            raise ValueError("Duplicate readout training identifier")
        x = torch.cat(
            (x, features(base, tok, [r[k] for r in more for k in ("pause", "invite")]))
        )
        rows += more
        additional["extra_training_sha256"] = file_sha(extra)
    y = torch.tensor([-1.0, 1.0] * len(rows))
    mean = x.mean(0)
    z = x - mean
    weight = z.T @ torch.linalg.solve(z @ z.T + 0.1 * torch.eye(len(y)), y)
    out.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        stage = Path(tmp) / "readout"
        stage.mkdir()
        save_file(
            {"mean": mean.contiguous(), "weight": weight.contiguous()},
            stage / "head.safetensors",
        )
        save(
            stage / "receipt.json",
            {
                "parent_weights_sha256": BASE_SHA,
                "training_sha256": file_sha(DATA / "train-floor.json"),
                **additional,
                "ridge_penalty": 0.1,
                "cutoff": 0,
                "examples": len(y),
                "train_correct": int((((z @ weight) > 0) == (y > 0)).sum()),
                "fit_ids": [r["id"] for r in rows],
                "readout_sha256": file_sha(stage / "head.safetensors"),
            },
        )
        stage.rename(out)
    print("Saved floor readout", flush=True)


class Seat:
    def __init__(
        self, base_dir, *, parent_reply=False, remind=True, focused=False, head_dir=HEAD
    ):
        base, self.tok = load_parent(base_dir)
        self.model = load_adapter(base, NEW).eval()
        self.base = base
        self.parent_reply = parent_reply
        self.remind = remind
        self.focused = focused
        self.head_dir = head_dir
        r = read(head_dir / "receipt.json")
        if (
            r["parent_weights_sha256"] != BASE_SHA
            or file_sha(head_dir / "head.safetensors") != r["readout_sha256"]
        ):
            raise ValueError("Readout identity mismatch")
        self.head = load_file(head_dir / "head.safetensors")

    def act(self, db, actor, visit):
        view = db.observe(actor, visit)
        if view["role"] != "resident" or view["turn"] != "resident":
            raise ValueError("The resident may only act on its turn")
        status = view.get("request", {}).get("status")
        if status in ("held", "cancelled") or not view["last_spoke"]:
            applied = db.act(actor, visit, view["revision"], room.PASS)
            return {
                "choice": "yield",
                "source": status or "guest yielded without new words",
                "generation": None,
                "applied_revision": applied["applied_revision"],
            }
        latest = view["messages"][-1]["text"]
        margin = None
        if status != "released":
            with self.model.disable_adapter():
                x = features(self.base, self.tok, [latest])[0]
            margin = ((x - self.head["mean"]) @ self.head["weight"]).item()
        speak = status == "released" or margin > 0
        result = None
        if speak:
            text = resident_prompt(view, focused=self.focused, remind=self.remind)
            with self.model.disable_adapter() if self.parent_reply else nullcontext():
                try:
                    result = reply_to(self.model, self.tok, text)
                except ContextLimitError as exc:
                    result = {
                        "prompt_sha256": digest(text),
                        "ended": False,
                        "reply": "",
                        "generated_tokens": 0,
                        "reason": str(exc),
                    }
            action = (
                room.SAY + result["reply"]
                if result["ended"] and result["reply"]
                else room.UNDELIVERED
            )
        else:
            action = room.PASS
        applied = db.act(actor, visit, view["revision"], action)
        return {
            "latest_sha256": digest(latest),
            "margin": margin,
            "choice": "speak" if speak else "yield",
            "generation": result,
            "applied_revision": applied["applied_revision"],
        }


def visit(seat, db_path):
    db = Store(db_path)
    vid = db.enter("Commons resident", room.ROOM, "resident", uuid4().hex)["visit"]
    try:
        return seat.act(db, "Commons resident", vid)
    finally:
        db.leave("Commons resident", vid)


def run_demo(seat):
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for index, case in enumerate(fixtures("test-floor.json")):
            db = Store(Path(tmp) / (case["id"] + ".sqlite"))
            ids = {
                role: db.enter(role, room.ROOM, role, "arrive")["visit"]
                for role in room.ROLES
            }
            db.act("guest", ids["guest"], 0, room.OPEN + case["topic"])
            turns = []
            for intent in ("invite", "pause") if index == 1 else ("pause", "invite"):
                v = db.observe("guest", ids["guest"])
                db.act("guest", ids["guest"], v["revision"], room.SAY + case[intent])
                before = db.observe("observer", ids["observer"])["messages"]
                receipt = seat.act(db, "resident", ids["resident"])
                after = db.observe("observer", ids["observer"])
                if (
                    after["turn"] != "guest"
                    or after["messages"][: len(before)] != before
                ):
                    raise ValueError("Transcript or guest floor not preserved")
                turns.append(
                    {
                        "intent": intent,
                        **receipt,
                        "observer_delta": after["messages"][len(before) :],
                    }
                )
            seen = db.observe("observer", ids["observer"])["messages"]
            for role, vid in ids.items():
                db.leave(role, vid)
            rec = snapshot(db, room.ROOM)
            if replay(rec["events"], room.ROOM) != rec["verified"]:
                raise ValueError("Room replay failed")
            rows.append(
                {
                    "id": case["id"],
                    "turns": turns,
                    "observer_transcript": seen,
                    "room_record": rec,
                }
            )
    return {
        "adapter_sha256": file_sha(NEW / "adapter_model.safetensors"),
        "head_sha256": file_sha(seat.head_dir / "head.safetensors"),
        "test_sha256": file_sha(DATA / "test-floor.json"),
        "rooms": rows,
    }


def model_record(demo):
    # A fresh visit gets its own IDs and timestamps in the room ledger.
    return {
        **demo,
        "rooms": [
            {key: value for key, value in r.items() if key != "room_record"}
            for r in demo["rooms"]
        ],
    }


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=("fit", "demo", "revisit", "turn"))
    cli.add_argument("parent_dir", type=Path)
    cli.add_argument(
        "--parent-reply",
        action="store_true",
        help="Use the unadapted parent for a live turn.",
    )
    cli.add_argument(
        "--db",
        type=Path,
        help="Existing local visitor database containing a guest turn",
    )
    cli.add_argument(
        "--head-dir",
        type=Path,
        default=HEAD,
        help="Use a saved floor readout for a live turn.",
    )
    args = cli.parse_args()
    if (args.parent_reply or args.head_dir != HEAD) and args.action != "turn":
        cli.error("Model options are available for turn")
    if args.action == "fit":
        fit_head(*load_parent(args.parent_dir))
    elif args.action in {"demo", "revisit"}:
        result = run_demo(Seat(args.parent_dir))
        path = RESULT / "visits.json"
        if args.action == "demo":
            RESULT.mkdir(parents=True, exist_ok=True)
            save_new(path, result)
        elif model_record(result) != model_record(read(path)):
            raise ValueError("Model decisions or visitor-visible replies changed")
        else:
            print(
                "Reload reproduced all six decisions, margins, and visitor-visible replies."
            )
    else:
        if not args.db or not args.db.is_file():
            cli.error("turn requires --db pointing to an existing local room database")
        print(
            visit(
                Seat(
                    args.parent_dir,
                    parent_reply=args.parent_reply,
                    head_dir=args.head_dir,
                ),
                args.db,
            )
        )
