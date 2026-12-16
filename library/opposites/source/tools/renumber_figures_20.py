#!/usr/bin/env python3
"""Renumber Figures 4/5, 14/15 and 33/34 in a Revision 20 package (Claude, Revision 20, 2026-11-20).

  python3 -I renumber_figures_20.py PACKAGE_ROOT [--check]

READ_LOG_20 row 53: the Revision 19 anchors put the plates of Figures 5, 15 and 34 before those
of Figures 4, 14 and 33. The printed number follows reading order (J3), so the numbers swap; each
plate keeps its stable source ID, its anchor section, its title and its operations. Master 20's
Appendix L already carries the new numbers.

Files changed, each keyed by the printed number:
  figures/reading_order_concordance_08.csv   reader_figure for stable IDs 25/29, 42/43, 55/56
  FIGURE_SECTIONS_20.tsv                     the figure column of the six rows (rows re-sorted)
  atlas/source_figures_15.json               "number" of the six records (file order kept: stable IDs)
  atlas/Atlas_of_Figures_20.json             "number" of the six figures (re-sorted by number)
  atlas/Atlas_of_Figures_20.tsv              the number column of the six rows (re-sorted)
  atlas/figure_mapping_15.json               operations[].figure_numbers (each list kept sorted)
Every change is asserted against the stable ID it belongs to, and every operation's figure list
is checked against its stable IDs through the concordance. Formatting and line endings are kept;
a file is re-sorted only if it was sorted by printed number before. With --check, nothing is
written; the script reports whether the package already carries the new numbers.
Adapted from the supplied Claude tool: versioned records target Revision 20.
Not changed: Revision 19 labelled records, PLACEMENT_NOTES_19.tsv, and
atlas/source_figures_18_snapshot.json (a snapshot; compare it by stable_id, not by number).
"""
import csv
import io
import json
import sys
from pathlib import Path

# printed number before -> after, with the stable source ID that must sit at the old number
SWAP = {4: (5, 29), 5: (4, 25), 14: (15, 43), 15: (14, 42), 33: (34, 56), 34: (33, 55)}
NEW = {stable: new for old, (new, stable) in SWAP.items()}


def concordance(root, write):
    p = root / 'figures/reading_order_concordance_08.csv'
    eol = '\r\n' if b'\r\n' in p.read_bytes() else '\n'
    rows = list(csv.DictReader(p.open(newline='', encoding='utf-8')))
    fields = list(rows[0].keys())
    done = all(int(r['reader_figure']) == NEW[int(r['stable_source_id'])] for r in rows if int(r['stable_source_id']) in NEW)
    if not done:
        for r in rows:
            old = int(r['reader_figure'])
            if old in SWAP:
                new, stable = SWAP[old]
                assert int(r['stable_source_id']) == stable, (old, r)
                r['reader_figure'] = str(new)
        rows.sort(key=lambda r: int(r['reader_figure']))
        assert [int(r['reader_figure']) for r in rows] == list(range(1, 117))
        if write:
            buf = io.StringIO()
            w = csv.DictWriter(buf, fieldnames=fields, lineterminator=eol)
            w.writeheader(); w.writerows(rows)
            p.write_bytes(buf.getvalue().encode('utf-8'))
    return p.name, done


def sections(root, write):
    p = root / 'FIGURE_SECTIONS_20.tsv'
    lines = p.read_text(encoding='utf-8').split('\n')
    head = [l for l in lines if l.startswith('#')]
    body = [l for l in lines if l and not l.startswith('#')]
    cols, rows = body[0], [l.split('\t') for l in body[1:]]
    # the anchors themselves identify the plates: 4 at 28.6 (stable 29), 5 at 28.4 (stable 25) ...
    anchor = {29: ('28', '6'), 25: ('28', '4'), 43: ('47', '8'), 42: ('47', '5'), 56: ('65', '7'), 55: ('65', '3')}
    now = {int(r[0]): (r[1], r[2]) for r in rows}
    done = all(now[NEW[s]] == a for s, a in anchor.items())
    if not done:
        for r in rows:
            old = int(r[0])
            if old in SWAP:
                new, stable = SWAP[old]
                assert (r[1], r[2]) == anchor[stable], (old, r[:3])
                r[0] = str(new)
        rows.sort(key=lambda r: int(r[0]))
        assert [int(r[0]) for r in rows] == list(range(1, 117))
        if write:
            p.write_text('\n'.join(head + [cols] + ['\t'.join(r) for r in rows]) + '\n', encoding='utf-8')
    return p.name, done


def json_records(root, name, write):
    p = root / 'atlas' / name
    data = json.loads(p.read_text(encoding='utf-8'))
    recs = data if isinstance(data, list) else data['figures']
    sid = 'stable_id' if 'stable_id' in recs[0] else None
    assert sid, f'{name}: no stable_id field'
    done = all(int(r['number']) == NEW[int(r[sid])] for r in recs if int(r[sid]) in NEW)
    if not done:
        was_sorted = [int(r['number']) for r in recs] == list(range(1, 117))
        for r in recs:
            old = int(r['number'])
            if old in SWAP:
                new, stable = SWAP[old]
                assert int(r[sid]) == stable, (name, old)
                r['number'] = new if isinstance(r['number'], int) else str(new)
        if was_sorted:
            recs.sort(key=lambda r: int(r['number']))
        assert sorted(int(r['number']) for r in recs) == list(range(1, 117))
        if write:
            p.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return name, done


def atlas_tsv(root, write):
    p = root / 'atlas/Atlas_of_Figures_20.tsv'
    raw = p.read_bytes().decode('utf-8')
    # the licence line ends in LF; the header and rows end in CRLF (as delivered)
    pre, rest = raw.split('\n', 1)
    eol = '\r\n' if '\r\n' in rest else '\n'
    lines = rest.split(eol)
    cols = lines[0]
    rows = [l.split('\t') for l in lines[1:] if l]
    ci = cols.split('\t')
    n_i, s_i = ci.index('number'), ci.index('stable_id')
    done = all(int(r[n_i]) == NEW[int(r[s_i])] for r in rows if int(r[s_i]) in NEW)
    if not done:
        for r in rows:
            old = int(r[n_i])
            if old in SWAP:
                new, stable = SWAP[old]
                assert int(r[s_i]) == stable, ('tsv', old)
                r[n_i] = str(new)
        rows.sort(key=lambda r: int(r[n_i]))
        assert [int(r[n_i]) for r in rows] == list(range(1, 117))
        if write:
            p.write_bytes((pre + '\n' + eol.join([cols] + ['\t'.join(r) for r in rows]) + eol).encode('utf-8'))
    return p.name, done


def operation_map(root, write):
    p = root / 'atlas/figure_mapping_15.json'
    data = json.loads(p.read_text(encoding='utf-8'))
    conc = list(csv.DictReader((root / 'figures/reading_order_concordance_08.csv').open(newline='', encoding='utf-8')))
    number = {int(r['stable_source_id']): int(r['reader_figure']) for r in conc}
    # the concordance may or may not be renumbered yet (--check before a run): derive both views
    renumbered = all(number[s] == n for s, n in NEW.items())
    new_of = dict(number) if renumbered else {s: SWAP.get(n, (n,))[0] for s, n in number.items()}
    old_of = {s: SWAP.get(n, (n,))[0] for s, n in new_of.items()}
    done = True
    for op in data['operations']:
        want_new = sorted(new_of[int(s)] for s in op['stable_ids'])
        want_old = sorted(old_of[int(s)] for s in op['stable_ids'])
        have = [int(x) for x in op['figure_numbers']]
        if have == want_new:
            continue
        assert have == want_old, ('operation', op['id'], have, want_old)
        done = False
        op['figure_numbers'] = want_new
    if not done and write:
        p.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return p.name, done


def main():
    root = Path(sys.argv[1])
    write = '--check' not in sys.argv
    results = [concordance(root, write), sections(root, write),
               json_records(root, 'source_figures_15.json', write),
               json_records(root, 'Atlas_of_Figures_20.json', write), atlas_tsv(root, write),
               operation_map(root, write)]
    for name, done in results:
        print(('already renumbered: ' if done else ('renumbered: ' if write else 'NOT renumbered: ')) + name)
    if not write and not all(d for _, d in results):
        sys.exit(1)


if __name__ == '__main__':
    main()
