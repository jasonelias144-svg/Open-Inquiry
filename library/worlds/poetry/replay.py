"""Rebuild charters and poems from their event stream before issuing a reading copy."""

import json
from collections import Counter
from dataclasses import replace
from pathlib import Path

from salon import Charter, Room, POETS, FORMS, OPENINGS, check_line, offer


def require(condition, message):
    if not condition:
        raise ValueError(message)


def render(folder):
    folder = Path(folder)
    rooms, counts, ancestry = {}, Counter(), {}
    anthology = ["# Poems from the rooms", "", "The demo uses scripted lines. Seat labels identify roles.", ""]
    sections = []
    current = None
    closed = False
    delivery = "conversation"
    decisions = []
    with (folder / "events.jsonl").open() as stream:
        for index, line in enumerate(stream, 1):
            e = json.loads(line)
            k = e["kind"]
            require(e["event"] == index and not closed, f"broken sequence at {index}")
            if k == "opened":
                delivery = e.get("delivery", "conversation")
                require(
                    delivery in ("conversation", "page"), "unknown delivery protocol"
                )
                require(index == 1 and e["poets"] == list(POETS), "wrong opening")
            elif k == "room":
                data = dict(e["room"])
                data["charter"] = Charter(**data["charter"])
                room = Room(**data)
                parent = e["parent"]
                require(room.id not in rooms and room.revision == 1, "duplicate room")
                require(
                    room.seed_kind in ("blank", "poem", "topic")
                    and bool(room.seed) == (room.seed_kind != "blank"),
                    "invalid seed",
                )
                if parent:
                    old = rooms[parent["id"]]
                    require(
                        e["founder"] in POETS
                        and old.revision == parent["revision"]
                        and difference(old.charter, room.charter) == 1,
                        "invalid room lineage",
                    )
                else:
                    require(
                        (room.title, room.seed_kind, room.seed, room.charter)
                        in OPENINGS
                        and e["founder"] == "host",
                        "unknown host room",
                    )
                rooms[room.id] = room
                ancestry[room.id] = dict(
                    title=room.title, founder=e["founder"], parent=parent
                )
            elif k == "begin":
                room = rooms[e["room"]]
                require(
                    current is None
                    and room.revision == e["revision"]
                    and e["gathering"] == len(sections) + 1,
                    "invalid poem opening",
                )
                current = {
                    "room": room,
                    "number": e["gathering"],
                    "lines": [],
                    "authors": [],
                    "first": POETS.index(e["first"]),
                    "attempt": 0,
                }
            elif k == "line":
                require(current is not None, "offer outside poem")
                room = current["room"]
                lines = current["lines"]
                poet = POETS[(current["first"] + len(lines)) % 2]
                current["attempt"] += 1
                require(
                    (e["room"], e["gathering"], e["poet"], e["slot"], e["attempt"])
                    == (
                        room.id,
                        current["number"],
                        poet,
                        len(lines) + 1,
                        current["attempt"],
                    )
                    and current["attempt"] <= 3,
                    "wrong poet or attempt",
                )
                verse = offer(e["raw"])
                reason = check_line(room, lines, verse, delivery)
                require(
                    (verse, reason) == (e["line"], e["reason"]),
                    "line validation disagrees",
                )
                if reason:
                    counts["rejected_offers"] += 1
                else:
                    lines.append(verse)
                    current["authors"].append(poet)
                    current["attempt"] = 0
                    counts["accepted_lines"] += 1
            elif k == "poem":
                require(current is not None, "poem missing opening")
                room = current["room"]
                require(
                    (e["room"], e["revision"], e["gathering"], e["lines"], e["authors"])
                    == (
                        room.id,
                        room.revision,
                        current["number"],
                        current["lines"],
                        current["authors"],
                    ),
                    "poem transcription differs",
                )
                require(
                    (e["ending"] == "complete")
                    == (len(e["lines"]) == FORMS[room.charter.form]),
                    "incorrect ending",
                )
                require(
                    e["ending"]
                    in ("complete", "time limit", "unfinished after three offers"),
                    "unknown ending",
                )
                if e["ending"] == "unfinished after three offers":
                    require(current["attempt"] == 3, "prematurely stopped")
                counts[e["ending"]] += 1
                sections.append((room, e))
                current = None
            elif k == "choice":
                require(
                    e["chosen"] in e["options"]
                    and e["chosen"] == e["evidence"]["square"],
                    "choice outside recorded menu",
                )
                decisions.append(e)
            elif k == "amendment":
                old = rooms[e["room"]]
                charter = Charter(**e["proposed"])
                require(
                    e["proposer"] != e["voter"]
                    and set((e["proposer"], e["voter"])) == set(POETS)
                    and difference(old.charter, charter) == 1,
                    "invalid amendment",
                )
                require(
                    decisions[-1]["chosen"] == e["verdict"]
                    and decisions[-1]["poet"] == e["voter"]
                    and e["verdict"] in ("adopt", "decline"),
                    "missing vote",
                )
                require(
                    e["prior"] == old.revision
                    and e["revision"] == old.revision + (e["verdict"] == "adopt"),
                    "incorrect revision",
                )
                if e["verdict"] == "adopt":
                    rooms[old.id] = replace(
                        old, revision=e["revision"], charter=charter
                    )
                counts["votes_" + e["verdict"]] += 1
            elif k == "founded":
                require(
                    ancestry[e["child"]]["founder"] == e["poet"]
                    and ancestry[e["child"]]["parent"] == e["parent"],
                    "founder mismatch",
                )
                counts["rooms_founded"] += 1
            elif k == "closed":
                require(
                    current is None
                    and e["gatherings"] == len(sections)
                    and e["rooms"] == len(rooms),
                    "incomplete closing",
                )
                closed = True
            elif k not in ("kept", "founding_abstained"):
                raise ValueError(f"unknown event {k}")
    require(closed, "run is still open")
    for room, e in sections:
        c = room.charter
        anthology.extend(
            [
                f"## {e['gathering']}. {room.title}",
                "",
                f"{room.id} · revision {room.revision} · {c.form} · {c.cap} words per line · {c.link}",
                "",
            ]
        )
        if c.invitation:
            anthology.extend(["Poets’ rule — " + c.invitation, ""])
        if room.seed:
            anthology.extend(
                [
                    "Seed " + room.seed_kind,
                    "",
                    *["> " + ln for ln in room.seed.splitlines()],
                    "",
                ]
            )
        anthology.extend(
            [
                *[ln + "  " for ln in e["lines"]],
                "",
                " / ".join(e["authors"]) + " · " + e["ending"],
                "",
            ]
        )
    report = {"gatherings": len(sections), "rooms": ancestry, "counts": dict(counts)}
    (folder / "anthology.md").write_text("\n".join(anthology) + "\n")
    (folder / "verified-poetry.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    )
    return dict(gatherings=len(sections), rooms=len(rooms), counts=dict(counts))


def difference(a, b):
    return sum(
        getattr(a, k) != getattr(b, k) for k in ("form", "link", "cap", "invitation")
    )


if __name__ == "__main__":
    import sys

    print(render(Path(sys.argv[1])))
