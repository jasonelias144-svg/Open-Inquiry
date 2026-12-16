"""Two Repair Shops: an addressed question reserves the floor for the recipient."""

import json

ROOM = "two-repair-shops"
TITLE = "Two Repair Shops"
ROLES = ("clerk", "steward", "owner", "observer")
SEATS = ROLES[:-1]
SHOPS = ("East", "West")
RULES = (
    "A returned pump is still broken. Propose an addressed work order, ask other seats "
    "what they observed, then file the final order. Use JSON actions from your menu. "
    "An addressed question reserves a reply. After the foreman acts, the owner may close "
    "the hearing or return with the unresolved pump."
)
BRIEF = (
    "Each day four ordinary pumps and two brass pumps arrive. Ordinary repairs clear daily. "
    "Only one shop has brass tools. Either tickets go to the wrong shop and the equipped "
    "shop is staffed, or tickets reach the equipped shop and its shift is vacant. "
    "Each staffed brass shift handles two pumps, oldest first. MOVE_TICKETS sends all brass "
    "tickets to the stated shop for one day; ADD_SHIFT adds a shift at the stated shop for "
    "one day. HOLD keeps the normal arrangements."
)
ORDER_FIELDS = {
    "verb": ["ADD_SHIFT", "MOVE_TICKETS", "HOLD"],
    "shop": {
        "choices": ["East", "West"],
        "required_for": ["ADD_SHIFT", "MOVE_TICKETS"],
        "omit_for": ["HOLD"],
    },
}
TICKET = "BR-001"
ROUTE = "West"
TOOLS = "East"


def fresh():
    return {
        "day": 5,
        "phase": "proposal",
        "waiting": 8,
        "owner_repaired": False,
        "draft": None,
        "questions": [],
        "conversation": [],
        "orders": [],
        "daybook": {
            "day": 4,
            "order": {"verb": "ADD_SHIFT", "shop": "East"},
            "ordinary_repaired": 4,
            "brass_repaired": 0,
            "waiting": 8,
        },
    }


def role_due(state):
    if state["phase"] == "closed":
        return None
    if state["phase"] == "outcome":
        return "owner"
    if state["questions"]:
        return state["questions"][-1]["to"]
    return "clerk"


def evidence(state, role):
    if role == "clerk":
        return {
            "routing": {
                "source": "dispatch ledger",
                "day": state["day"],
                "fact": f"The normal delivery address for brass tickets is {ROUTE}.",
            }
        }
    if role == "steward":
        return {
            "tools": {
                "source": "equipment register",
                "day": state["day"],
                "fact": f"The brass tools are installed at {TOOLS}.",
            }
        }
    if role == "owner":
        condition = "repaired" if state["owner_repaired"] else "still broken"
        return {
            "receipt": {
                "source": "owner’s intake receipt",
                "day": 1,
                "ticket": TICKET,
                "fact": f"This brass pump was booked at {ROUTE} under {TICKET}.",
            },
            "inspection": {
                "source": "owner’s pump inspection",
                "day": state["day"],
                "ticket": TICKET,
                "fact": f"My pump is {condition}.",
            },
        }
    return {}


def menu(state, role):
    if role not in SEATS or role != role_due(state):
        return {}
    if state["phase"] == "proposal":
        return {"propose": ORDER_FIELDS}
    if state["phase"] == "outcome":
        return {"close": {}} if state["owner_repaired"] else {"reopen": {}, "close": {}}
    # A participant already awaiting a reply cannot be summoned back onto the same stack.
    waiting = {q["from"] for q in state["questions"]}
    targets = [other for other in SEATS if other != role and other not in waiting]
    options = {} if "preview" in state else {"preview": {}}
    speech = {
        "text": "1–600 characters",
        "cite": {"optional": list(evidence(state, role))},
    }
    if targets:
        options["ask"] = {"to": targets, **speech}
    if state["questions"]:
        options.update({"reply": speech, "pass": {}})
    else:
        options["file"] = ORDER_FIELDS
    return options


def public(state, role):
    return {
        "brief": BRIEF,
        "day": state["day"],
        "phase": state["phase"],
        "turn": role_due(state),
        "waiting": state["waiting"],
        "daybook": state["daybook"],
        "proposal": state["draft"],
        "foreman_preview": state.get("preview"),
        "pending": state["questions"],
        "conversation": state["conversation"],
        "orders": state["orders"],
        "your_evidence": evidence(state, role),
        "menu": menu(state, role),
    }


def check_keys(action, required, optional=()):
    if not required <= action.keys() or action.keys() - required - set(optional):
        raise ValueError("Unexpected or missing action fields.")


def named_order(action):
    verb = action.get("verb")
    if verb == "HOLD":
        check_keys(action, {"op", "verb"})
        return {"verb": verb}
    check_keys(action, {"op", "verb", "shop"})
    if verb not in ("MOVE_TICKETS", "ADD_SHIFT") or action["shop"] not in SHOPS:
        raise ValueError(
            "Choose a listed work order and its literal East or West address."
        )
    return {"verb": verb, "shop": action["shop"]}


def project_day(state, order):
    destination = order["shop"] if order["verb"] == "MOVE_TICKETS" else ROUTE
    shifts = 1 + int(order == {"verb": "ADD_SHIFT", "shop": TOOLS})
    available = state["waiting"] + 2
    served = min(available, 2 * shifts) if destination == TOOLS else 0
    # BR-001 is the oldest unserved brass ticket in this case.
    repaired = state["owner_repaired"] or served > 0
    return {
        "day": state["day"],
        "order": order,
        "opening_waiting": state["waiting"],
        "arrivals": 6,
        "ordinary_repaired": 4,
        "brass_repaired": served,
        "waiting": available - served,
        "owner_ticket": TICKET,
        "owner_repaired": repaired,
    }


def enact(state, order):
    receipt = {
        **project_day(state, order),
        "proposed": state["draft"],
        "revised": order != state["draft"],
    }
    if "preview" in state:
        receipt["earlier_preview"] = state["preview"]
    return {
        **state,
        "phase": "outcome",
        "waiting": receipt["waiting"],
        "owner_repaired": receipt["owner_repaired"],
        "orders": [*state["orders"], receipt],
        "daybook": receipt,
    }


def advance(state, raw):
    action = json.loads(raw)
    if (
        not isinstance(action, dict)
        or "op" not in action
        or not isinstance(action["op"], str)
    ):
        raise ValueError("Use a JSON object with an op from the current menu.")
    role = role_due(state)
    options = menu(state, role)
    op = action["op"]
    if op not in options:
        raise ValueError("This action is unavailable on the current turn.")
    if op == "propose":
        return {**state, "phase": "council", "draft": named_order(action)}
    if op == "preview":
        check_keys(action, {"op"})
        preview = {
            "kind": "forecast",
            "requested_by": role,
            "if_filed": project_day(state, state["draft"]),
        }
        return {**state, "preview": preview}
    if op == "file":
        return enact(state, named_order(action))
    if op in ("reopen", "close"):
        check_keys(action, {"op"})
        if op == "close":
            return {**state, "phase": "closed"}
        new_day = {**state, "day": state["day"] + 1, "phase": "proposal", "draft": None}
        new_day.pop("preview", None)
        return new_day

    stack = state["questions"].copy()
    line = {"day": state["day"], "speaker": role, "op": op}
    if op == "pass":
        check_keys(action, {"op"})
    else:
        required = {"op", "text", "to"} if op == "ask" else {"op", "text"}
        check_keys(action, required, ("cite",))
        text = action["text"]
        if not isinstance(text, str) or not text.strip() or len(text) > 600:
            raise ValueError("Supply 1–600 characters of speech.")
        line["text"] = text.strip()
        if "cite" in action:
            own = evidence(state, role)
            if not isinstance(action["cite"], str) or action["cite"] not in own:
                raise ValueError("Choose a record from your own evidence.")
            line["citation"] = own[action["cite"]]
    if op == "ask":
        if action["to"] not in options["ask"]["to"]:
            raise ValueError("Choose an eligible seat to address.")
        line["to"] = action["to"]
        stack.append({"from": role, "to": line["to"]})
    else:
        line["to"] = stack.pop()["from"]
    return {**state, "questions": stack, "conversation": [*state["conversation"], line]}
