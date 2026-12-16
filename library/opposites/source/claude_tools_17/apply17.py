"""Claude, Revision 17: apply the term edits to Master 16.

Usage: python3 -I apply17.py MASTER16 OUT REPORT.json EDITS.tsv [EDITS.tsv ...]

Each edit names a line of Master 16, an exact text that occurs once on that line,
and its replacement. The change applied is the smallest span in which the old and
new texts differ, located at that one occurrence; spans on one line may not
overlap. A replacement of "<DELETE-LINE>" removes the line, and the old text must
then be the whole line. A replacement may contain newlines (new table rows or a
new glossary entry). All edits refer to Master 16, so their order does not matter.
"""
import csv, json, sys

DELETE = '<DELETE-LINE>'


def change_span(old, new):
    """Smallest (start, end, replacement) in old's coordinates that turns old into new."""
    p = 0
    while p < min(len(old), len(new)) and old[p] == new[p]:
        p += 1
    s = 0
    while s < min(len(old), len(new)) - p and old[-1 - s] == new[-1 - s]:
        s += 1
    return p, len(old) - s, new[p:len(new) - s]


def main():
    m16, out, rep_path, *edit_files = sys.argv[1:]
    lines = open(m16, encoding='utf-8').read().split('\n')
    spans, deletes, n_edits = {}, set(), 0
    for path in edit_files:
        rows = list(csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'))
        for r in rows:
            n = int(r['line']); old, new = r['old'], r['new']
            line = lines[n - 1]
            if line.count(old) != 1:
                sys.exit(f'{path}: line {n}: old text occurs {line.count(old)} times: {old!r}')
            n_edits += 1
            if new == DELETE:
                if old != line:
                    sys.exit(f'{path}: line {n}: a deletion must name the whole line')
                deletes.add(n)
                continue
            at = line.index(old)
            a, b, rep = change_span(old, new)
            spans.setdefault(n, []).append((at + a, at + b, rep, path))
    for n, sp in spans.items():
        if n in deletes:
            sys.exit(f'line {n}: both edited and deleted')
        sp.sort()
        for (a1, b1, _, p1), (a2, b2, _, p2) in zip(sp, sp[1:]):
            if a2 < b1:
                sys.exit(f'line {n}: overlapping edits ({p1}, {p2})')
    out_lines = []
    for n, line in enumerate(lines, 1):
        if n in deletes:
            continue
        for a, b, rep, _ in sorted(spans.get(n, []), reverse=True):
            line = line[:a] + rep + line[b:]
        out_lines.append(line)
    open(out, 'w', encoding='utf-8').write('\n'.join(out_lines))
    json.dump({'edits': n_edits, 'lines_edited': len(spans), 'lines_deleted': sorted(deletes),
               'lines_in': len(lines), 'lines_out': sum(l.count('\n') + 1 for l in out_lines)},
              open(rep_path, 'w'), indent=1)
    print(f'{n_edits} edits on {len(spans)} lines, {len(deletes)} lines deleted -> {out}')


if __name__ == '__main__':
    main()
