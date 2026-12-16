"""Render a phone-sized film from a prefix of a verified decision ledger."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from PIL import ImageDraw
from world import Garden
from session import replay
from view import draw, film, font


def make_opening(ledger, folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    rows = [json.loads(line) for line in Path(ledger).read_text().splitlines()]
    _, proof = replay(rows)
    decisions = {r["tick"]: r for r in rows if r["kind"] == "gardener"}
    g0 = rows[0]
    family = {}

    def events(e):
        if e["kind"] == "hybrid" and "birth" not in family:
            family["birth"] = e
        if e["kind"] == "landing" and e["id"] == family.get("birth", {}).get("id"):
            family["landing"] = e

    world = Garden(g0["seed"], g0["condition"], events)
    trail = []
    with TemporaryDirectory() as temp:
        paths = []
        for t in range(proof["verified_through"] + 1):
            if t:
                world.step()
            if t in decisions:
                world.tend(decisions[t]["actor"], decisions[t]["choice"])
            birth = family.get("birth")
            if birth:
                r = world.rafts.get(birth["id"])
                if r:
                    if not trail:
                        trail.append(tuple(birth["at"]))
                    trail.append((r.x, r.y))
                elif t == family.get("landing", {}).get("tick"):
                    trail.append(tuple(family["landing"]["at"]))
            if t % 3 and t != proof["verified_through"]:
                continue
            image = draw(world)
            if t == proof["verified_through"]:
                image.save(folder / "garden.png", optimize=True)
            if trail:
                ink = ImageDraw.Draw(image)
                pts = [(32 + round(x * 2), 84 + round(y * 2)) for x, y in trail]
                if len(pts) > 1:
                    ink.line(pts, fill="#172320", width=7)
                    ink.line(pts, fill="#fff1ae", width=3)
                for x, y in [pts[0], pts[-1]]:
                    ink.ellipse(
                        (x - 7, y - 7, x + 7, y + 7), outline="#111b1b", width=6
                    )
                    ink.ellipse(
                        (x - 7, y - 7, x + 7, y + 7), outline="#ffeba5", width=3
                    )
                ident = birth["id"]
                state = "rooted" if "landing" in family else "travelling"
                ink.text(
                    (image.width - 32, image.height - 100),
                    f"First hybrid #{ident} · {state}",
                    font=font(20),
                    fill="#ffeba5",
                    anchor="ra",
                )
            path = Path(temp) / f"{t:04d}.png"
            image.save(path)
            paths.append(path)
        film(paths, folder / "garden.gif")
    if world.signature() != proof["signature"]:
        raise ValueError("film differs from replay")
    (folder / "first-hybrid.json").write_text(
        json.dumps(
            dict(
                verification=proof,
                tracked=family,
                trail=[(round(x, 3), round(y, 3)) for x, y in trail],
            ),
            indent=2,
        )
        + "\n"
    )
    return proof, family


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("ledger", type=Path)
    p.add_argument("folder", type=Path)
    a = p.parse_args()
    print(make_opening(a.ledger, a.folder))
