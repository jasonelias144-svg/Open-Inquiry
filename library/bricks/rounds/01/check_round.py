"""Re-run round 1's Brick tests and compare every outcome with the record.

Round 1 was run on 2026-12-26 (Python 3.11, torch 2.5.1 CPU, numpy 2.1.3,
pytest 8.3.4, pyyaml 6.0.2; review/requirements-lock.txt). This script runs
each Brick's tests the way DeepSeek's handoff says, collects every test's
outcome, and compares the set with expected-outcomes.json. A mismatch is
reported and the exit code is 1. Seven failures are expected: they are
round 1's findings, not breakage of this check.

Usage: python3 -B check_round.py            (compare)
       python3 -B check_round.py --record   (rewrite expected-outcomes.json)
"""
import json
import os
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
BRICKS = ["tokens", "embeddings", "typed_attention", "control_gate", "experiment"]
EXPECTED = HERE / "expected-outcomes.json"


def run(brick):
    with tempfile.TemporaryDirectory() as tmp:
        report = Path(tmp) / "report.xml"
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        subprocess.run([sys.executable, "-B", "-m", "pytest", "tests/", "-q", "-p", "no:cacheprovider",
                        f"--junitxml={report}"], cwd=HERE / "bricks" / brick, env=env,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
        if not report.exists():
            return {"<collection>": "error"}
        outcomes = {}
        for case in ET.parse(report).getroot().iter("testcase"):
            name = f"{case.get('classname')}::{case.get('name')}"
            kids = {child.tag for child in case}
            outcomes[name] = ("failed" if "failure" in kids else "error" if "error" in kids
                              else "skipped" if "skipped" in kids else "passed")
        return outcomes


def main():
    got = {brick: run(brick) for brick in BRICKS}
    if "--record" in sys.argv:
        EXPECTED.write_text(json.dumps(got, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        print("recorded", sum(len(v) for v in got.values()), "outcomes")
        return
    want = json.loads(EXPECTED.read_text(encoding="utf-8"))
    problems = 0
    for brick in BRICKS:
        g, w = got.get(brick, {}), want.get(brick, {})
        for name in sorted(set(g) | set(w)):
            if g.get(name) != w.get(name):
                problems += 1
                print(f"MISMATCH {brick} {name}: expected {w.get(name)}, got {g.get(name)}")
        passed = sum(v == "passed" for v in g.values())
        print(f"{brick:16s} {passed} passed, {len(g) - passed} not passed")
    total = sum(len(v) for v in got.values())
    passed = sum(v == "passed" for b in got.values() for v in b.values())
    print(f"total {passed}/{total} passed; {problems} outcome(s) differ from the record")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
