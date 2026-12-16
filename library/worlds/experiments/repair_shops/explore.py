"""Play both sides of a fresh local hearing without a model or an account."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory

from world_visits import repairs
from world_visits.store import Store

from .trial import ACTORS, HERE, open_hearing, read


def prompt(label):
    value = input(label).strip()
    if value.lower() == "quit":
        raise EOFError
    return value


def choose(label, options):
    while True:
        value = prompt(f"{label} ({' / '.join(options)}): ")
        for option in options:
            if option.lower() == value.lower():
                return option
        print("Choose one of the printed options, or type quit.")


def choose_action(view):
    op = choose("Action", view["menu"])
    result = {"op": op}
    if op in ("propose", "file"):
        result["verb"] = choose("Work order", view["menu"][op]["verb"])
        if result["verb"] != "HOLD":
            result["shop"] = choose("Shop", repairs.SHOPS)
    if op in ("ask", "reply"):
        if op == "ask":
            result["to"] = choose("Give the floor to", view["menu"][op]["to"])
        result["text"] = prompt("Your words: ")
        cite = choose("Record to attach", ["none", *view["your_evidence"]])
        if cite != "none":
            result["cite"] = cite
    return result


def main():
    print(
        "Two Repair Shops. You play the seat holding the floor. Type quit to leave this temporary hearing."
    )
    with TemporaryDirectory() as directory:
        store = Store(Path(directory) / "visits.db")
        ids = {
            role: store.enter(actor, repairs.ROOM, role, "local-demo")["visit"]
            for role, actor in ACTORS.items()
        }

        def view(role):
            return store.observe(ACTORS[role], ids[role])

        def act(role, **action):
            return store.act(
                ACTORS[role], ids[role], view(role)["revision"], json.dumps(action)
            )

        try:
            open_hearing(act, read(HERE / "fixture.json"))
            public = view("owner")
            print(public["brief"])
            print("Yesterday's repair book:", json.dumps(public["daybook"]))
            print("Clerk asks:", public["conversation"][-1]["text"])
            while public["turn"]:
                role = public["turn"]
                turn = view(role)
                print(f"\nDay {turn['day']} · {ACTORS[role]} ({role})")
                for name, record in turn["your_evidence"].items():
                    print(f"{name}: {record['fact']}")
                action = choose_action(turn)
                try:
                    public = act(role, **action)
                except ValueError as err:
                    print(str(err))
                    continue
                op = action["op"]
                if op == "preview":
                    print(
                        "If filed:", json.dumps(public["foreman_preview"]["if_filed"])
                    )
                if op == "file":
                    print("Repair book:", json.dumps(public["daybook"]))
                if op in ("ask", "reply", "pass"):
                    print(
                        "Recorded:",
                        json.dumps(public["conversation"][-1], ensure_ascii=False),
                    )
            print("The owner closed the hearing.")
        except (EOFError, KeyboardInterrupt):
            print("\nLeaving the temporary hearing.")
        finally:
            for role, vid in ids.items():
                store.leave(ACTORS[role], vid)


if __name__ == "__main__":
    main()
