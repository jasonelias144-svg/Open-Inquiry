"""Two alternating seats. Only spoken turns enter the conversation transcript."""

ROOM = "listening-table"
TITLE = "The Listening Table"
ROLES = ("guest", "resident", "observer")
RULES = (
    "The guest opens a topic and takes the first turn. Each seat can speak or yield. "
    "Yielding hands the floor to the other seat without adding a line to the conversation. "
    "All decisions, including unsuccessful deliveries, appear in room activity."
    " The guest may hold a request for later, replace it, release it or cancel it."
)
PASS = "Yield the floor"
UNDELIVERED = "Unable to deliver"
OPEN = "Open topic: "
SAY = "Say: "
HOLD = "Hold request: "
REPLACE = "Replace request: "
RELEASE = "Release request: "
CANCEL = "Cancel request: "


def fresh():
    return {"topic": "", "turn": "guest", "messages": [], "last_spoke": False}


def role_due(state):
    return state["turn"]


def _text(action, prefix, limit):
    if not isinstance(action, str) or not action.startswith(prefix):
        raise ValueError(f"Supply text beginning with {prefix!r}.")
    text = action[len(prefix) :].strip()
    if not 0 < len(text) <= limit:
        raise ValueError(f"Use 1 to {limit} characters.")
    return text


CONTROLS = (HOLD, REPLACE, RELEASE, CANCEL)


def guest_controls(request):
    return (REPLACE, RELEASE, CANCEL) if request else (HOLD,)


def advance(state, action):
    if not state["topic"]:
        return dict(state, topic=_text(action, OPEN, 500))
    speaker = role_due(state)
    request = state.get("request", {})
    status = request.get("status")
    messages = state["messages"]
    updated = state.copy()
    if speaker == "resident" and status in ("held", "cancelled") and action != PASS:
        raise ValueError("The guest has asked for quiet. Yield the floor.")
    if action != PASS and not (speaker == "resident" and action == UNDELIVERED):
        prefix = SAY
        if speaker == "guest" and isinstance(action, str):
            prefix = next((p for p in CONTROLS if action.startswith(p)), SAY)
        line = _text(action, prefix, 3500)
        messages = [*messages, {"speaker": speaker, "text": line}]
        if prefix in CONTROLS:
            if prefix not in guest_controls(request):
                raise ValueError("This request control is unavailable at this turn.")
            if prefix in (HOLD, REPLACE):
                updated["request"] = {"status": "held", "text": line}
            elif prefix == RELEASE:
                updated["request"] = {**request, "status": "released"}
            else:
                updated["request"] = {"status": "cancelled"}
    if speaker == "resident" and status in ("released", "cancelled"):
        if status == "released" and action in (PASS, UNDELIVERED):
            updated["request"] = {**request, "status": "held"}
        else:
            del updated["request"]
    return dict(
        updated,
        turn="resident" if speaker == "guest" else "guest",
        messages=messages,
        last_spoke=len(messages) > len(state["messages"]),
    )


def guest_departed(state):
    if "request" not in state:
        return state
    updated = dict(state, turn="guest", last_spoke=False)
    del updated["request"]
    return updated


def public(state, role):
    due = role == role_due(state)
    prefix = (SAY if state["topic"] else OPEN) if due else None
    menu = [{"action": PASS}] if due and state["topic"] else []
    request = state.get("request", {})
    if due and role == "resident" and request.get("status") in ("held", "cancelled"):
        prefix = None
    controls = []
    if due and role == "guest" and state["topic"]:
        controls = list(guest_controls(request))
    return {
        "topic": state["topic"],
        "turn": role_due(state),
        "messages": state["messages"],
        "last_spoke": state["last_spoke"],
        "text_action_prefix": prefix,
        "request_actions": controls,
        "request": dict(request),
        "menu": menu,
    }
