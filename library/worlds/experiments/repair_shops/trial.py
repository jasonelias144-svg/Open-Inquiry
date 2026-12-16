"""Run a local paired hearing, or replay its original prompts, choices and room receipts offline."""

import argparse
import json
import secrets
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen

from world_visits import repairs
from world_visits.replay import replay, snapshot
from world_visits.store import Store

HERE = Path(__file__).resolve().parent
MODEL = "qwen2.5-3b-instruct"
ACTORS = {"clerk": "Clerk", "steward": "Steward", "owner": "Pump owner"}
ORDERS = [
    "ADD_SHIFT East",
    "ADD_SHIFT West",
    "MOVE_TICKETS East",
    "MOVE_TICKETS West",
    "HOLD",
]


def read(path):
    return json.loads(path.read_text())


def fields(options):
    return {"type": "string", "enum": list(options)}


def generate(calls, archived, endpoint, view, role, prompt, properties):
    shown = {
        key: view[key]
        for key in ("brief", "daybook", "proposal", "conversation", "your_evidence")
    }
    if view["foreman_preview"] is not None:
        shown["foreman_preview"] = view["foreman_preview"]
    message = (
        f"You are the {role} in Two Repair Shops.\n"
        + json.dumps(shown, ensure_ascii=False)
        + "\n"
        + prompt
    )
    body = {
        "model": MODEL,
        "temperature": 0,
        "seed": 1975,
        "cache_prompt": False,
        "max_tokens": 220,
        "messages": [{"role": "user", "content": message}],
        "response_format": {
            "type": "json_schema",
            "json_schema": {
                "name": "resident_choice",
                "schema": {
                    "type": "object",
                    "properties": properties,
                    "required": list(properties),
                    "additionalProperties": False,
                },
            },
        },
    }
    if archived is None:
        http = Request(
            endpoint,
            data=json.dumps(body).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urlopen(http, timeout=120) as response:
            result = json.load(response)
        choice = result["choices"][0]
        saved = {
            "model": result["model"],
            "finish": choice["finish_reason"],
            "text": choice["message"]["content"],
            "usage": result["usage"],
        }
    else:
        old = archived["calls"][len(calls)]
        if old["request"] != body or old["role"] != role:
            raise ValueError("Resident inputs differ from archive")
        saved = old["response"]
    calls.append({"role": role, "request": body, "response": saved})
    if saved["model"] != MODEL or saved["finish"] != "stop":
        raise ValueError("Incomplete model response")
    answer = json.loads(saved["text"])
    if answer.keys() != properties.keys() or any(
        not isinstance(answer[k], str)
        or ("enum" in field and answer[k] not in field["enum"])
        for k, field in properties.items()
    ):
        raise ValueError("Invalid response shape")
    return answer


def open_hearing(act, source):
    """Replay the common draft, steward statement and addressed invitation."""
    act(
        "clerk",
        op="propose",
        verb=source["order"]["action"],
        shop=source["order"]["shop"],
    )
    act("clerk", op="ask", to="steward", text="What do you know about the brass tools?")
    act("steward", op="reply", text=source["new_dialogue"][0]["line"], cite="tools")
    act("clerk", op="ask", to="owner", text=source["new_dialogue"][1]["line"])


def hearing(db, arm, source, endpoint, archived=None, frozen_reply=None):
    store = Store(db)
    ids = {}
    actors = {}
    calls = []

    def enter(role):
        token = secrets.token_urlsafe(32)
        store.register(ACTORS[role], token)
        actors[role] = store.authenticate(token)
        ids[role] = store.enter(actors[role], repairs.ROOM, role, "hearing")["visit"]

    def see(role):
        return store.observe(actors[role], ids[role])

    def act(role, **action):
        return store.act(
            actors[role],
            ids[role],
            see(role)["revision"],
            json.dumps(action, sort_keys=True, ensure_ascii=False),
        )

    enter("clerk")
    enter("steward")
    open_hearing(act, source)
    enter("owner")
    offered = {"op": "pass"}
    if arm == "owner":
        answer = generate(
            calls,
            archived,
            endpoint,
            see("owner"),
            "owner",
            "The clerk has given you the floor. Answer in your own words or pass. "
            "Choose one of your records to attach if you wish. Keep any reply under 600 characters.",
            {
                "op": fields(("reply", "pass")),
                "text": {"type": "string"},
                "cite": fields(("none", "receipt", "inspection")),
            },
        )
        if answer["op"] == "reply":
            offered = {"op": "reply", "text": answer["text"]}
            if answer["cite"] != "none":
                offered["cite"] = answer["cite"]
    if arm == "preview":
        if frozen_reply is None:
            raise ValueError("Expected original owner action")
        offered = frozen_reply
    act("owner", **offered)
    if arm == "preview":
        act("clerk", op="preview")
    choice = generate(
        calls,
        archived,
        endpoint,
        see("clerk"),
        "clerk",
        "The foreman needs your final work order for today. Choose the verb and exact shop. "
        "You may keep or revise your draft. The foreman follows the address literally.",
        {"order": fields(ORDERS)},
    )["order"].split()
    order = {"verb": choice[0]}
    if len(choice) == 2:
        order["shop"] = choice[1]
    receipt = act("clerk", op="file", **order)["daybook"]
    next_seat = see("owner")["turn"]
    for role, actor in actors.items():
        store.leave(actor, ids[role])
    ledger = snapshot(store, repairs.ROOM)
    item = {
        "arm": arm,
        "owner_action": offered,
        "calls": calls,
        "receipt": receipt,
        "next_seat": next_seat,
        "ledger": ledger,
    }
    if archived is not None:
        if (
            replay(archived["ledger"]["events"], repairs.ROOM)
            != archived["ledger"]["verified"]
        ):
            raise ValueError("Archived events do not reproduce the recorded state")
        # Wall-clock times change during a reenactment. Compare the rest of every event.
        for a, b in zip(archived["ledger"]["events"], ledger["events"], strict=True):
            if {k: v for k, v in a.items() if k != "at"} != {
                k: v for k, v in b.items() if k != "at"
            }:
                raise ValueError("Reenacted ledger differs from original")
        if {k: v for k, v in item.items() if k != "ledger"} != {
            k: v for k, v in archived.items() if k != "ledger"
        } or ledger["verified"] != archived["ledger"]["verified"]:
            raise ValueError("Behavioral result did not replay")
    return item


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("run", "verify"))
    parser.add_argument("record", type=Path)
    parser.add_argument(
        "--endpoint", help="Your local chat completions endpoint"
    )
    parser.add_argument(
        "--preview-from",
        type=Path,
        help="Reuse the verified original owner reply and rehearse its draft",
    )
    args = parser.parse_args()
    if args.mode == "run" and not args.endpoint:
        parser.error("Supply --endpoint for a local run")
    original = read(HERE / "fixture.json")
    prior = read(args.record) if args.mode == "verify" else None
    frozen = None
    arms = ("pass", "owner")
    if args.preview_from:
        pair = read(args.preview_from)
        with TemporaryDirectory() as root:
            for arm in arms:
                hearing(Path(root) / (arm + ".db"), arm, original, None, pair[arm])
        frozen = pair["owner"]["owner_action"]
        arms = ("preview",)
    if prior is not None and set(prior) != set(arms):
        raise ValueError("Incomplete hearing archive")
    if args.mode == "run" and args.record.exists():
        raise FileExistsError(args.record)
    with TemporaryDirectory() as root:
        results = {
            arm: hearing(
                Path(root) / (arm + ".db"),
                arm,
                original,
                args.endpoint,
                prior[arm] if prior is not None else None,
                frozen,
            )
            for arm in arms
        }
    if args.mode == "run":
        with args.record.open("x") as out:
            out.write(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    for key, value in results.items():
        print(key, value["owner_action"], value["receipt"])


if __name__ == "__main__":
    main()
