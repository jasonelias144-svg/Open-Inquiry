"""Prompt construction and validation for synthetic conversations."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INSTRUCTION = ("You are taking the next turn as a resident in a shared Commons room. "
               "Write one contribution in your own voice (up to 90 words). "
               "The other residents can reply. Return only what you would say in the room.")


def read(path):
    return json.loads(path.read_text())


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def prompt(case):
    turns = "\n\n".join(f"{row['speaker']}: {row['text']}" for row in case["history"])
    return f"{INSTRUCTION}\n\nRoom topic:\n{case['topic']}\n\nConversation so far:\n{turns}"


def resident_prompt(view, *, focused, remind):
    text = prompt({"topic": view["topic"], "history": view["messages"]})
    request = view.get("request", {})
    if request.get("status") == "released" and remind:
        text += "\n\nThe guest's active request in their own words:\n" + request["text"]
    if focused or request.get("status") == "released":
        text += "\n\nGive the help the guest is asking for now. Give one concrete answer in one or two sentences, using what is available in the room."
    return text


SUITES = {"transfer": "transfer/cases.json"}


def cases_and_models(suite):
    cases = read(ROOT / SUITES[suite])
    registry = read(ROOT / "families.json")
    if any(registry[c["family"]]["split"] != "development" for c in cases):
        raise ValueError("Invalid development family")
    return cases, {}
