"""Index the project's conversation records and search them.

The records are plain-text files, one conversation (or one compiled text) per
file. In most of them a line that begins with "::" opens one of Jason's turns,
which runs to the first blank line; the collaborator's reply runs from there
to the next such line. Text before the first mark, and records with no marks
at all, are labelled "unmarked".

The index is a SQLite full-text index built on the machine that holds the
records. It is never committed: the records stay where they are kept (the
Drive's OP-Project-History folder and open-inquiry-private), and anyone who
holds a copy can rebuild the same index and check a result against the file.

    python3 -B tools/records_search.py build --db ~/records-index.sqlite DIR [DIR ...]
    python3 -B tools/records_search.py search --db ~/records-index.sqlite 'HAL OR Odyssey'
    python3 -B tools/records_search.py search --db ~/records-index.sqlite Odyssey --who jason --full
    python3 -B tools/records_search.py files --db ~/records-index.sqlite

The index holds the full text of the records, so build it outside any Git
checkout; build refuses a path inside one, inside an indexed folder, or on a
file that is not an index, and creates the index readable by its owner only.

A result names its record and lines, such as "011-04-Test_Dialogue 1", which
are the line numbers grep -n and sed -n use. The files command lists each
indexed file with its SHA-256, so a citation can name the exact bytes it was
read from.

Queries use SQLite's FTS5 syntax: words are joined by AND, "a phrase" in
double quotes, OR, NOT, NEAR(a b, 10) and prefix* all work, and matching
ignores case and accents. Put anything with punctuation in double quotes:
'"2001: A Space Odyssey"', '"self-reference"'. AND, NEAR and phrases match within
one passage only. --grep then keeps only passages that also match a Python
regular expression, which is how to make a match case-sensitive:
--grep '\\bHAL\\b' drops "Hal" and "hal".
"""
from fnmatch import fnmatch
from hashlib import sha256
from pathlib import Path
import argparse
import os
import re
import sqlite3
import sys
import tempfile

SCHEMA_VERSION = 3
# A passage longer than this is split at a blank line in its last half, or at
# the limit itself if there is none, so a result points to a few dozen lines
# rather than to a whole long reply.
MAX_LINES = 60
WHO = ('jason', 'reply', 'unmarked')


def turns(lines):
    """Split a record's lines into (who, first, last) turns, 1-based.

    A line starting with '::' opens a turn of Jason's, which runs to the
    first blank line after it; the reply runs from there to the line before
    the next '::' line. A file with no '::' line is one unmarked turn.
    Blank lines at either end of a turn are trimmed; empty turns are dropped.
    """
    n = len(lines)
    starts = [i for i, line in enumerate(lines) if line.startswith('::')]
    if not starts:
        spans = [('unmarked', 0, n - 1)]
    else:
        spans = []
        if starts[0] > 0:
            spans.append(('unmarked', 0, starts[0] - 1))
        for k, s in enumerate(starts):
            end = (starts[k + 1] if k + 1 < len(starts) else n) - 1
            e = s
            while e + 1 <= end and lines[e + 1].strip():
                e += 1
            spans.append(('jason', s, e))
            if e < end:
                spans.append(('reply', e + 1, end))
    out = []
    for who, a, b in spans:
        while a <= b and not lines[a].strip():
            a += 1
        while b >= a and not lines[b].strip():
            b -= 1
        if a <= b:
            out.append((who, a + 1, b + 1))
    return out


def passages(lines):
    """Turns, with long ones split into pieces of at most MAX_LINES lines,
    each cut at the last blank line in the piece's second half, or at the
    limit if there is none. Yields (who, part, first, last), 1-based: part
    numbers the record's turns in order, Jason's, replies and unmarked text
    alike."""
    for t, (who, a, b) in enumerate(turns(lines), 1):
        while a <= b:
            if b - a + 1 <= MAX_LINES:
                yield who, t, a, b
                break
            cut = None
            for j in range(a + MAX_LINES - 1, a + MAX_LINES // 2 - 1, -1):
                if not lines[j - 1].strip():
                    cut = j
                    break
            if cut is None:
                cut = a + MAX_LINES - 1
            end = cut
            while end > a and not lines[end - 1].strip():
                end -= 1
            yield who, t, a, end
            a = cut + 1
            while a <= b and not lines[a - 1].strip():
                a += 1


def read_lines(path):
    """The file's bytes, its lines as grep counts them (split on '\\n' only,
    with a trailing '\\r' removed and undecodable bytes replaced), and the
    number of undecodable byte sequences."""
    data = path.read_bytes()
    text = data.decode('utf-8', errors='replace')
    bad = text.count('\ufffd') - data.count('\ufffd'.encode())
    # A byte-order mark is not text: drop it so a mark on line 1 is seen.
    lines = text.removeprefix('\ufeff').split('\n')
    if lines and lines[-1] == '':
        lines.pop()
    return data, [line[:-1] if line.endswith('\r') else line for line in lines], bad


def in_git_tree(path):
    for d in [path, *path.parents]:
        if (d / '.git').exists():
            return d
    return None


def is_index(path):
    """True for an index this tool built (any schema version)."""
    try:
        con = sqlite3.connect(Path(path).resolve().as_uri() + '?mode=ro', uri=True)
        try:
            tables = {r[0] for r in con.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'")}
            if not {'meta', 'files', 'passages'} <= tables:
                return False
            return bool(con.execute("SELECT 1 FROM meta WHERE key = 'schema'").fetchone())
        finally:
            con.close()
    except sqlite3.DatabaseError:
        return False


def check_db_path(db, dirs):
    """Refuse an index path that could overwrite a record or land in a
    repository: the index holds the records' full text."""
    p = Path(db).resolve()
    if not p.parent.is_dir():
        sys.exit(f'refusing --db {db}: there is no folder {p.parent}')
    if p.suffix == '.txt':
        sys.exit(f'refusing --db {db}: a .txt file could be a record')
    for d in dirs:
        if p.parent == d or d in p.parents:
            sys.exit(f'refusing --db {db}: it is inside the indexed folder {d}')
    repo = in_git_tree(p.parent)
    if repo:
        sys.exit(f'refusing --db {db}: it is inside the Git checkout {repo}, '
                 'and the index holds the records\' full text')
    if p.exists() and not is_index(p):
        sys.exit(f'refusing --db {db}: it exists and is not a records index')


def record_name(path):
    return path.name[:-4] if path.name.endswith('.txt') else path.name


def build(db, dirs):
    dirs = [Path(d).resolve() for d in dirs]
    for d in dirs:
        if not d.is_dir():
            sys.exit(f'not a directory: {d}')
    check_db_path(db, dirs)
    # Each file once (folders may overlap). A file is named by itself when it
    # is found directly, and otherwise by the first link to it that is found,
    # so a link to a file outside the folders is cited by its own name.
    # Links to folders are not followed (rglob does not follow them). Hidden
    # files and folders (a name starting with '.') are skipped.
    found = {}
    for d in dirs:
        for p in sorted(d.rglob('*.txt')):
            if any(part.startswith('.') for part in p.relative_to(d).parts):
                continue
            if not p.is_file():
                continue
            real = p.resolve()
            if real == p or real not in found:
                found[real] = p
    files = sorted(found.values())
    names = {}
    for p in files:
        names.setdefault(record_name(p), []).append(p)
    dup = {k: v for k, v in names.items() if len(v) > 1}
    if dup:
        sys.exit('two files with the same record name: ' + '; '.join(
            ', '.join(str(p) for p in v) for v in dup.values()))
    target = Path(db).resolve()
    # A new, private temporary file beside the index (mode 0600), so a failed
    # build leaves the old index as it was and nothing else is overwritten.
    fd, name = tempfile.mkstemp(dir=target.parent, prefix=target.name + '.', suffix='.tmp')
    os.close(fd)
    tmp = Path(name)
    con = None
    try:
        con = sqlite3.connect(tmp)
        con.executescript('''
            CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT);
            CREATE TABLE files (
                record TEXT PRIMARY KEY, path TEXT, sha256 TEXT, bytes INTEGER,
                lines INTEGER, jason_turns INTEGER, replaced INTEGER);
            CREATE TABLE parts (
                id INTEGER PRIMARY KEY, record TEXT, who TEXT, turn INTEGER,
                first INTEGER, last INTEGER);
            CREATE VIRTUAL TABLE passages USING fts5(
                text, tokenize = "unicode61 remove_diacritics 2");
        ''')
        con.execute('INSERT INTO meta VALUES (?, ?)', ('schema', str(SCHEMA_VERSION)))
        total = 0
        for p in sorted(files, key=record_name):
            data, lines, bad = read_lines(p)
            rec = record_name(p)
            parts = list(passages(lines))
            for who, t, a, b in parts:
                total += 1
                con.execute('INSERT INTO parts VALUES (?, ?, ?, ?, ?, ?)',
                            (total, rec, who, t, a, b))
                con.execute('INSERT INTO passages (rowid, text) VALUES (?, ?)',
                            (total, '\n'.join(lines[a - 1:b])))
            jason = len({t for who, t, _, _ in parts if who == 'jason'})
            con.execute('INSERT INTO files VALUES (?, ?, ?, ?, ?, ?, ?)', (
                rec, str(p), sha256(data).hexdigest(), len(data), len(lines),
                jason, bad))
        con.commit()
        con.close()
        con = None
        os.replace(tmp, target)
    except BaseException:
        if con is not None:
            con.close()
        for leftover in (tmp, Path(str(tmp) + '-journal')):
            leftover.unlink(missing_ok=True)
        raise
    print(f'{len(files)} files, {total} passages -> {db}')


def connect(db):
    if not Path(db).is_file():
        sys.exit(f'no index at {db}; run the build command first')
    con = sqlite3.connect(Path(db).resolve().as_uri() + '?mode=ro', uri=True)
    try:
        (v,), = con.execute("SELECT value FROM meta WHERE key = 'schema'")
    except (sqlite3.DatabaseError, ValueError):
        sys.exit(f'{db} is not a records index')
    if v != str(SCHEMA_VERSION):
        sys.exit(f'{db} was built by schema {v}; rebuild it')
    return con


def search(db, query, who=None, record=None, grep=None, limit=20, full=False):
    con = connect(db)
    sql = ('SELECT p.record, p.who, p.turn, p.first, p.last, passages.text, '
           "snippet(passages, 0, '[', ']', ' … ', 24) "
           'FROM passages JOIN parts p ON p.id = passages.rowid '
           'WHERE passages MATCH ?')
    args = [query]
    if who:
        sql += ' AND p.who = ?'
        args.append(who)
    sql += ' ORDER BY p.record, p.first'
    try:
        rows = con.execute(sql, args).fetchall()
    except sqlite3.OperationalError as e:
        sys.exit(f'query not understood ({e}); put words with punctuation in '
                 'double quotes, and see the query syntax in records_search.py --help')
    if record:
        rows = [r for r in rows if fnmatch(r[0], record)]
    if grep:
        try:
            rx = re.compile(grep)
        except re.error as e:
            sys.exit(f'--grep is not a valid regular expression ({e})')
        rows = [r for r in rows if rx.search(r[5])]
    shown = rows if limit <= 0 else rows[:limit]
    for rec, w, turn, a, b, text, snip in shown:
        where = f'{rec} {a}' if a == b else f'{rec} {a}-{b}'
        if full:
            print(f'== {where} ({w}, part {turn} of the record)')
            print(text)
            print()
        else:
            print(f'{where} ({w}): ' + ' '.join(snip.split()))
    print(f'-- {len(rows)} passage(s) in {len({r[0] for r in rows})} record(s)'
          + (f'; first {len(shown)} shown' if len(shown) < len(rows) else ''))
    return rows


def list_files(db):
    con = connect(db)
    for rec, sha, size, lines, jason, bad in con.execute(
            'SELECT record, sha256, bytes, lines, jason_turns, replaced '
            'FROM files ORDER BY record'):
        note = f', {bad} undecodable' if bad else ''
        print(f'{sha}  {size:>9} bytes {lines:>7} lines {jason:>4} turns of Jason{note}  {rec}')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0],
                                 epilog=__doc__.split('\n\n', 1)[1],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    b = sub.add_parser('build', help='index every .txt file under the directories')
    b.add_argument('--db', required=True)
    b.add_argument('dirs', nargs='+')
    s = sub.add_parser('search', help='search the index')
    s.add_argument('--db', required=True)
    s.add_argument('query')
    s.add_argument('--who', choices=WHO, help="only Jason's turns, replies, or unmarked text")
    s.add_argument('--record', help='only records whose name matches this pattern, such as 014-*')
    s.add_argument('--grep', help='only passages that also match this regular expression')
    s.add_argument('--limit', type=int, default=20, help='results to print; 0 for all')
    s.add_argument('--full', action='store_true', help='print each passage in full')
    f = sub.add_parser('files', help='list the indexed files with their SHA-256')
    f.add_argument('--db', required=True)
    a = ap.parse_args(argv)
    if a.cmd == 'build':
        build(a.db, a.dirs)
    elif a.cmd == 'search':
        search(a.db, a.query, a.who, a.record, a.grep, a.limit, a.full)
    else:
        list_files(a.db)


if __name__ == '__main__':
    main()
