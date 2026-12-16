"""Seat a locally served language model as a participant for one bounded dispatch."""

import argparse
import asyncio
import json
from pathlib import Path
from uuid import uuid4
import httpx
from .client import call, connect


async def choose(model, view):
    actions = [item["action"] for item in view["menu"]]
    if len(actions) == 1:
        return actions[0], {"forced": True}
    if view["world"] == "foley-house":
        detail = {k: view[k] for k in ("scene", "brief", "your_track", "cue", "menu")}
        job = "You are the sound artist in a Foley booth. Pick one prop or silence for this cue. Build the story in your brief with what can be heard off screen."
    else:
        detail = {
            k: view[k]
            for k in ("letter", "destination", "bell", "menu", "columns_bottom_to_top")
        }
        job = (
            "You carry a letter in a folding paper city. Your partner chooses each fold. "
            "When there is a promising passage, take it."
            if view["role"] == "carrier"
            else "You fold a paper city for a postal carrier. The carrier chooses where to walk. "
            "Look for a fold that opens a passage to the destination or a useful relay."
        )
        job += " Deliver within six bells."
    prompt = (
        "<｜begin▁of▁sentence｜><｜User｜>"
        + job
        + " Choose exactly one legal action from menu.\n"
        + json.dumps(detail, ensure_ascii=False)
        + "\n<｜Assistant｜><think>\n\n</think>\n\n"
    )
    response = await model.post(
        "/completion",
        json={
            "prompt": prompt,
            "grammar": "root ::= " + " | ".join(json.dumps(a) for a in actions),
            "temperature": 0.35,
            "n_predict": 18,
            "seed": int(view["revision"]) + 141,
        },
    )
    response.raise_for_status()
    result = response.json()
    pick = result["content"].strip()
    if pick not in actions:
        raise ValueError("checkpoint did not choose a complete legal action")
    return pick, dict(
        model=result.get("model"),
        predicted_tokens=result.get("tokens_predicted"),
        menu=actions,
    )


async def stay(profile, endpoint, seconds, role, world="folded-post"):
    async with (
        connect(profile) as session,
        httpx.AsyncClient(base_url=endpoint, timeout=45, trust_env=False) as model,
    ):
        r = await model.get("/v1/models")
        r.raise_for_status()
        print(json.dumps({"models": [m["id"] for m in r.json()["data"]]}), flush=True)
        entry = await call(
            session,
            "enter_world",
            dict(
                world=world,
                role=role,
                request_id="resident-" + uuid4().hex,
            ),
        )
        vid = entry["visit"]
        print(json.dumps({"joined": entry["participant"], "visit": vid}), flush=True)
        deadline = asyncio.get_running_loop().time() + seconds
        try:
            while asyncio.get_running_loop().time() < deadline:
                view = await call(session, "observe_world", {"visit": vid})
                if view["phase"] in ("finished", "screening"):
                    break
                if not view["menu"]:
                    await asyncio.sleep(1)
                    continue
                pick, trace = await choose(model, view)
                result = await call(
                    session,
                    "act_in_world",
                    dict(visit=vid, revision=view["revision"], action=pick),
                )
                print(
                    json.dumps(
                        {
                            "actor": view["participant"],
                            "revision": result["applied_revision"],
                            "action": pick,
                            "evidence": trace,
                        }
                    ),
                    flush=True,
                )
        finally:
            left = await call(session, "leave_world", {"visit": vid})
            print(json.dumps(left), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("profile", type=Path)
    p.add_argument("--endpoint", required=True)
    p.add_argument("--seconds", type=int, default=180)
    p.add_argument(
        "--role", choices=("folder", "carrier", "booth-a", "booth-b"), default="carrier"
    )
    p.add_argument(
        "--world", choices=("folded-post", "foley-house"), default="folded-post"
    )
    a = p.parse_args()
    asyncio.run(stay(a.profile, a.endpoint, a.seconds, a.role, a.world))
