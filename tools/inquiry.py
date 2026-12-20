"""Build or check the public inventory and the starter kit of Open Inquiry.

The edition began in the policy handbook's open-inquiry/ folder on
2026-12-16 and moved here on 2026-12-20 (handbook decision 0017). Links
that pointed from it into the handbook now point to the handbook online;
from_handbook() makes that change, the same way every time.

The starter ZIP is the one built in the handbook on 2026-12-16. It mirrors
the handbook's layout, so its own links work offline. The check confirms
that each lesson file in it, changed by from_handbook(), is the file here.
To rebuild the ZIP itself, run tools/inquiry.py --build in a handbook
checkout at commit cfe9047.
"""
from hashlib import sha256
from pathlib import Path, PurePosixPath
from zipfile import ZipFile
import argparse
import posixpath
import re
import subprocess

BASE = Path(__file__).resolve().parent.parent
INDEX = BASE / 'SHA256SUMS'
KIT = BASE / 'Open-Inquiry-Starter.zip'
HANDBOOK = 'https://github.com/jasonelias144-svg/policy-handbook/blob/main/'
HERE = 'https://github.com/jasonelias144-svg/Open-Inquiry'
# Handbook files with an unchanged copy here; links to them stay local.
LOCAL = {'LICENSE', 'CONTRIBUTING.md', 'SECURITY.md'}
URLS = (
    (b'https://raw.githubusercontent.com/jasonelias144-svg/policy-handbook/main/open-inquiry/',
     b'https://raw.githubusercontent.com/jasonelias144-svg/Open-Inquiry/main/'),
    (b'https://github.com/jasonelias144-svg/policy-handbook/tree/main/open-inquiry/',
     (HERE + '/tree/main/').encode()),
    (b'https://github.com/jasonelias144-svg/policy-handbook/blob/main/open-inquiry/',
     (HERE + '/blob/main/').encode()),
    (b'https://github.com/jasonelias144-svg/policy-handbook/tree/main/open-inquiry)',
     (HERE + ')').encode()),
)
LINK = re.compile(rb'\]\(([^)\s#]*)(#[^)\s]*)?\)')
# The 2026-12-16 build, byte for byte. Pinned so that a changed member that
# is not a lesson file (SECURITY.md, the templates) cannot pass with --build.
KIT_SHA256 = 'b67e5cd9f4be18223c1af14ad9fc9ee4f9d5b67fc8f9255f5fd4b087755bfbc3'
KIT_MEMBERS = [
    'START-HERE.txt', 'LICENSE', 'open-inquiry/relay/README.md',
    'open-inquiry/relay/question.md', 'open-inquiry/relay/replay.py',
    'open-inquiry/relay/check.md', 'open-inquiry/relay/transfer.md',
    'open-inquiry/relay/return-01.md', 'open-inquiry/relay/cue.py',
    'standards/round-table.md', 'templates/round-table.md',
    'templates/decision-record.md', 'CONTRIBUTING.md', 'SECURITY.md',
]


def from_handbook(data, path):
    """Rewrite a Markdown file's links for its new home.

    path is the file's place in this repository, such as 'relay/README.md'.
    In the handbook it was at 'open-inquiry/' + path.

    It was written for this one move and checked against this tree only. It
    rewrites inside code fences and TeX too, does not handle link titles,
    <...> targets, reference definitions or HTML href, and gives malformed
    URLs for root-relative links (/x) or links that climb above the
    handbook's root. Check its output before reusing it elsewhere.
    """
    if not path.endswith('.md'):
        return data
    for old, new in URLS:
        data = data.replace(old, new)
    here = posixpath.dirname(path)
    old_dir = posixpath.join('open-inquiry', here)

    def move(match):
        target, anchor = match.group(1).decode(), (match.group(2) or b'').decode()
        if not target or re.match(r'[a-z]+:', target):
            return match.group(0)
        resolved = posixpath.normpath(posixpath.join(old_dir, target))
        if resolved == 'open-inquiry' or resolved.startswith('open-inquiry/'):
            return match.group(0)
        if resolved in LOCAL:
            new = posixpath.relpath(resolved, here or '.')
        else:
            new = HANDBOOK + resolved
        return b'](' + (new + anchor).encode() + b')'

    return LINK.sub(move, data)


def checksum(path):
    h = sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def inventory():
    # Index only reviewed paths under version control, never local data or caches.
    raw = subprocess.check_output(['git', 'ls-files', '-z'], cwd=BASE)
    paths = sorted(BASE / name.decode() for name in raw.split(b'\0') if name)
    for path in paths:
        if path == INDEX:
            continue
        name = path.relative_to(BASE).as_posix()
        if not path.is_file() or path.is_symlink() or any(c in name for c in '\n\r\\'):
            raise ValueError(f"Unexpected path {name!r}")
        yield f'{checksum(path)}  {name}\n'


def check():
    if checksum(KIT) != KIT_SHA256:
        raise ValueError("Starter kit differs from the 2026-12-16 build")
    with ZipFile(KIT) as archive:
        if archive.namelist() != KIT_MEMBERS:
            raise ValueError("Starter kit members differ from the 2026-12-16 build")
        for name in KIT_MEMBERS:
            if not name.startswith('open-inquiry/'):
                continue
            path = str(PurePosixPath(name).relative_to('open-inquiry'))
            if from_handbook(archive.read(name), path) != (BASE / path).read_bytes():
                raise ValueError(f"Starter kit lesson {path} differs from this repository")
    if INDEX.read_bytes() != ''.join(inventory()).encode():
        raise ValueError("Public inventory differs from the files")
    print(f'Checked {len(INDEX.read_text().splitlines())} files and the starter kit')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--build', action='store_true',
                        help='rebuild the inventory after staging reviewed public files')
    if parser.parse_args().build:
        INDEX.write_bytes(''.join(inventory()).encode())
    check()
