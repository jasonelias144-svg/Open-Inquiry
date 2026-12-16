"""Provision a dedicated local profile for one trusted connector without printing its key."""

import argparse
import json
import os
import re
import secrets
from pathlib import Path
from .server import state_dir
from .store import Store


def provision(name, path, store):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,47}", name):
        raise ValueError("invalid participant label")
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    # The profile survives an interrupted registration; retry the same path.
    if not path.exists():
        key = secrets.token_urlsafe(32)
        temp = path.parent / ("." + secrets.token_hex(12))
        try:
            with open(
                os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w"
            ) as f:
                json.dump({"participant": name, "token": key}, f)
            try:
                os.link(temp, path)
            except FileExistsError:
                pass
        finally:
            temp.unlink(missing_ok=True)
    data = json.loads(path.read_text())
    if data["participant"] != name:
        raise ValueError("profile belongs to another participant")
    store.register(name, data["token"])
    print(f"Provisioned {name}.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("name")
    p.add_argument("profile", type=Path)
    a = p.parse_args()
    os.umask(0o077)
    provision(a.name, a.profile, Store(state_dir() / "room.sqlite3"))


if __name__ == "__main__":
    main()
