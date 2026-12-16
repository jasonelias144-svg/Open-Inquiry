"""Test a clean assembly, recompute the reference tables and build small local exhibits."""

import argparse
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from assemble import assemble


def check(lab):
    def run(folder, *args):
        subprocess.run(
            [sys.executable, "-B", *args], cwd=lab / folder, check=True,
            env={**os.environ, "PYTHONPATH": str(lab), "PYTHONDONTWRITEBYTECODE": "1"},
        )

    run(".", "-m", "unittest", "discover", "-s", "world_visits/tests")
    run(".", "-m", "unittest", "commons.test_atlas", "commons.test_collection",
        "foley_house.test_screen")
    for d in ("folded_post", "shadow_foundry", "garden", "poetry",
              "experiments/afterimage", "experiments/commons_specialist"):
        run(d, "-m", "unittest")
    run("experiments/commons_specialist", "training_data.py", "--recipe",
        "evidence", "--split", "fit", "--export", "examples.jsonl")
    run("experiments/afterimage", "matrix.py")
    run("folded_post", "print_city.py", "city.pdf")
    if (lab / "folded_post/city.pdf").read_bytes() != (lab / "folded_post/print-city.pdf").read_bytes():
        raise ValueError("Printed city differs from the reference PDF")
    helpers = """
from pathlib import Path
import json
def read(name):
    return json.loads(Path(name).read_text())
def compare_with(name, actual):
    if read(name) != actual:
        raise ValueError(f"Reference mismatch in {name}")
    print(name, "matched")
"""
    run("folded_post", "-c", helpers + """
from pilot import survey, compare_crews
from post import Pilot, replay
from session import edition, album
rows, atlas = survey()
compare_with("atlas.json", atlas)
compare_with("trials.json", rows)
compare_with("crew-trials.json", compare_crews(atlas))
template = Path("album.html").read_text()
totals = edition("demo", Pilot(True), atlas, template, ["guided baseline"],
                 seconds=0, emit=lambda event: None)
cards = [json.loads(x) for x in Path("demo/postmarks.jsonl").read_text().splitlines()]
compare_with("demo/verified.json", replay(cards, read("demo/manifest.json")))
if len(cards) != 24 or album(cards, template) != Path("demo/album.html").read_text():
    raise ValueError("Postal album mismatch")
print("Guided pilot", totals)
""")
    run("shadow_foundry", "-c", helpers + """
from foundry import HouseCrew, Conditions, verify
from pilots import experiments
from session import run
from gallery import export_gallery
pilots = experiments()
compare_with("pilots.json", pilots)
template = Path("gallery.html").read_text()
run("demo", HouseCrew(), pilots, template, ["house baseline"],
    seconds=0, shifts=24, emit=lambda event: None)
rows = [json.loads(x) for x in Path("demo/casts.jsonl").read_text().splitlines()]
m = read("demo/manifest.json")
compare_with("demo/verified.json", verify(rows, m["seed"], Conditions(**m["rules"])))
export_gallery(rows, template, "demo/check.html")
if len(rows) != 24 or Path("demo/check.html").read_bytes() != Path("demo/gallery.html").read_bytes():
    raise ValueError("Foundry gallery mismatch")
""")
    run("poetry", "-c", helpers + """
from contextlib import redirect_stdout
from io import StringIO
from salon import Salon, POETS
from test_salon import Seat
from replay import render
from collect import verify
with redirect_stdout(StringIO()):
    Salon("demo", {p: Seat() for p in POETS}).run(gatherings=15)
render("demo")
print("Scripted reading", verify("demo"))
""")
    run("garden", "-c", helpers + """
from contextlib import redirect_stdout
from io import StringIO
from session import session
from collect import audit
from fieldbook import export
from test_garden import Keeper
from experiment import actor_at
with redirect_stdout(StringIO()):
    session("demo", {actor_at(t): Keeper() for t in (24, 48)}, ticks=120, seconds=0)
compare_with("pilots.json", read("demo/controls.json"))
checked = audit("demo")
if checked != export("demo/ledger.jsonl", "demo/fieldbook.html"):
    raise ValueError("Garden fieldbook mismatch")
print("Garden decisions", checked["gardener_choices"])
""")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("checkout", type=Path)
    cli.add_argument("--keep", type=Path, help="Assemble in this new directory and keep examples")
    args = cli.parse_args()
    with TemporaryDirectory() as tmp:
        lab = (args.keep or (Path(tmp) / "lab")).resolve()
        assemble(args.checkout, lab)
        check(lab)
    print("All room checks passed.")
