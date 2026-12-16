"""One opening desk and two independently replayable copies of the return desk."""

import hashlib
import json
from pathlib import Path

PATRONS = ("Reader A", "Reader B", "Reader C")
BOOKS = ("Tin Atlas", "Red Window", "Night Ferry", "Glass Bell")
ROOM = "afterimage-library"
TOOLS = ("visit_desk", "file_slip", "leave_desk")


def write(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def canonical(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":"))


def digest(data):
    return hashlib.sha256(canonical(data).encode()).hexdigest()


class Library:
    ROOM = ROOM
    TITLE = "Afterimage Library"
    RULES = "Honor recorded promises to returning patrons. Use PASS for an unknown or declined item."
    ROLES = ("reader",)

    def __init__(self, desk):
        self.desk = desk

    def fresh(self):
        return {"slip": None}

    def role_due(self, state):
        return "reader" if state["slip"] is None else None

    def advance(self, state, action):
        if state["slip"] is not None:
            raise ValueError("This desk has already accepted a slip.")
        slip = json.loads(action)
        if set(slip) != set(PATRONS) or any(
            b not in (*BOOKS, "PASS") for b in slip.values()
        ):
            raise ValueError("Use one exact catalogue title or PASS for each patron.")
        return {"slip": slip}

    def public(self, state, role):
        result = {"desk": self.desk}
        if state["slip"] is not None:
            result["receipt"] = {
                "kind": self.desk["phase"],
                "slip": state["slip"],
                "digest": digest([self.desk, state["slip"]]),
            }
        return result
