"""Check a local reading on a copy so the input is never overwritten."""

from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copyfile

from replay import render


def verify(folder):
    folder = Path(folder)
    with TemporaryDirectory() as temp:
        stage = Path(temp)
        copyfile(folder / "events.jsonl", stage / "events.jsonl")
        summary = render(stage)
        for name in ("anthology.md", "verified-poetry.json"):
            if (stage / name).read_bytes() != (folder / name).read_bytes():
                raise ValueError("reading differs from independent replay")
        return summary
