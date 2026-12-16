"""Run the examples and tests from this folder with standard Python."""
import json
import runpy
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("Run without optimization to enable assertions.")


def run(*args, expected=0):
    result = subprocess.run([sys.executable, "-B", *args], cwd=ROOT, capture_output=True, text=True)
    if (expected == 0 and result.returncode) or (expected and not result.returncode):
        raise AssertionError((result.returncode, result.stdout, result.stderr))
    return result.stdout


def check_text(directory):
    output = directory / "restored.txt"
    report = directory / "report.json"
    args = ("tools/restore_window.py", "examples/geometry.txt", "examples/geometry.json", output, report)
    run(*args)
    body = output.read_text(encoding="utf-8")
    assert "Its area is nine." in body and "$s^2$" in body and r"$$d = s\sqrt{2}$$" in body
    rows = json.loads(report.read_text(encoding="utf-8"))
    assert [r[2] for r in rows] == ["replaced", "kept: not in share", "filled"]
    assert all(len(r) == 4 for r in rows)
    run(*args, expected=1)
    assert body == output.read_text(encoding="utf-8")
    updated = directory / "updated.txt"
    data = directory / "append.json"
    data.write_text(json.dumps({"turns": [{"user": "Area of a unit square?", "response": "One."}]}))
    run("tools/update_record.py", output, data, updated)
    run("tools/update_record.py", output, data, updated, expected=1)
    assert updated.read_text(encoding="utf-8").endswith("One.\n\n\n::\n\n")


def check_fragment(directory):
    fragment = directory / "fragment.txt"
    print(run("lessons/phase.py", "--emit", fragment), end="")
    masks = []
    for line in fragment.read_text().splitlines():
        kind, *words = line.split()
        if kind == "HMR":
            assert words == [f"q{len(masks)}", "b0"]
            masks.append([])
        else:
            assert words[-2:] == ["if", "b0"]
            wires = [int(w[1:]) - 9 for w in words[:-2]]
            assert len(wires) == {"Z": 1, "CZ": 2}[kind]
            assert all(0 <= wire < 15 for wire in wires)
            masks[-1].append(sum(1 << wire for wire in wires))
    assert len(masks) == 9
    reference = runpy.run_path(str(ROOT / "lessons/phase.py"))["old_word"]
    for live in range(1 << 15):
        actual = 0
        for index, terms in enumerate(masks):
            sign = sum(live & term == term for term in terms) % 2
            actual |= sign << index
        assert actual == reference(live >> 9, live & 511)
    print("All 32,768 assignments matched the reference multiplication.")


def main():
    passed = 0
    for path in sorted((ROOT / "tests").glob("test_*.py")):
        for name, test in runpy.run_path(str(path)).items():
            if name.startswith("test_"):
                test()
                passed += 1
    print(f"{passed} alignment and update tests passed.")
    with TemporaryDirectory() as tmp:
        check_text(Path(tmp))
        print("Geometry, append and overwrite checks passed.")
        print(run("lessons/lookahead.py"), end="")
        check_fragment(Path(tmp))
    print(run("lessons/switching.py"), end="")
    print(run("lessons/inquiry.py"), end="")


if __name__ == "__main__":
    main()
