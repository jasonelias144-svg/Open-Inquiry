"""Tests for records_search.py, on small records written here.

Run: python3 -B tools/test_records_search.py
"""
from contextlib import redirect_stdout
from unittest import mock
from hashlib import sha256
from io import StringIO
from pathlib import Path
import os
import sqlite3
import stat
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import records_search as rs  # noqa: E402

DIALOGUE = '''::First question about the Odyssey and HAL?

The reply begins here.
It mentions Hal, a name, and half a word.

::A second turn
that runs onto a second line.

Second reply, about Heidegger.
::Third turn, with no blank line before it.
'''


def run(*argv):
    out = StringIO()
    with redirect_stdout(out):
        rs.main(list(argv))
    return out.getvalue()


class Turns(unittest.TestCase):
    def test_turns_and_lines(self):
        lines = DIALOGUE.split('\n')[:-1]
        self.assertEqual(rs.turns(lines), [
            ('jason', 1, 1), ('reply', 3, 4),
            ('jason', 6, 7), ('reply', 9, 9),
            ('jason', 10, 10)])

    def test_text_before_the_first_mark_is_unmarked(self):
        lines = ['A preface.', '', '::A turn.', '', 'A reply.']
        self.assertEqual(rs.turns(lines), [
            ('unmarked', 1, 1), ('jason', 3, 3), ('reply', 5, 5)])

    def test_unmarked_file(self):
        self.assertEqual(rs.turns(['', 'one', 'two', '']), [('unmarked', 2, 3)])
        self.assertEqual(rs.turns(['', '']), [])

    def test_long_turn_is_split_at_blank_lines_and_covers_every_line(self):
        lines = []
        for k in range(30):
            lines += [f'line {k} a', f'line {k} b', f'line {k} c', '']
        parts = list(rs.passages(lines))
        self.assertGreater(len(parts), 1)
        self.assertTrue(all(b - a + 1 <= rs.MAX_LINES for _, _, a, b in parts))
        covered = {i for _, _, a, b in parts for i in range(a, b + 1)}
        text = {i + 1 for i, line in enumerate(lines) if line.strip()}
        self.assertTrue(text <= covered)
        self.assertTrue(all(lines[a - 1].strip() and lines[b - 1].strip()
                            for _, _, a, b in parts))

    def test_long_turn_is_cut_at_its_only_blank_line(self):
        lines = [f'x{i}' for i in range(1, 81)]
        lines[45 - 1] = ''
        self.assertEqual([(a, b) for _, _, a, b in rs.passages(lines)],
                         [(1, 44), (46, 80)])

    def test_whitespace_only_line_ends_a_turn_of_jasons(self):
        lines = ['::A turn', 'continued', '   \t', 'The reply.']
        self.assertEqual(rs.turns(lines), [('jason', 1, 2), ('reply', 4, 4)])

    def test_cut_takes_the_last_blank_in_the_second_half_only(self):
        lines = [f'x{i}' for i in range(1, 81)]
        lines[35 - 1] = lines[50 - 1] = ''
        self.assertEqual([(a, b) for _, _, a, b in rs.passages(lines)],
                         [(1, 49), (51, 80)])
        lines = [f'x{i}' for i in range(1, 81)]
        lines[10 - 1] = ''          # a blank in the first half only: hard cut
        self.assertEqual([(a, b) for _, _, a, b in rs.passages(lines)],
                         [(1, 60), (61, 80)])

    def test_turn_with_no_blank_lines_is_split_at_the_limit(self):
        lines = [f'x{i}' for i in range(150)]
        parts = list(rs.passages(lines))
        self.assertEqual([(a, b) for _, _, a, b in parts],
                         [(1, 60), (61, 120), (121, 150)])


# Line breaks other than '\n' that str.splitlines() would also split on, and
# bytes that are not UTF-8. A word after each must keep grep's line number.
ODD = (b'::Turn with CRLF\r\nalpha after crlf\r\n\r\n'
       b'reply \x0c bravo after a form feed\n'
       b'charlie after U+2028 \xe2\x80\xa8 delta\n'
       b'echo after NEL \xc2\x85 foxtrot\n'
       b'golf after a bad byte \xff hotel\n'
       b'a literal \xef\xbf\xbd replacement character\n'
       b'india on the last line, with no newline')


def grep_line(data, word):
    for n, line in enumerate(data.split(b'\n'), 1):
        if word.encode() in line:
            return n


class Index(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.recs = base / 'records'
        (self.recs / 'sub').mkdir(parents=True)
        (self.recs / '011-04-Test_Dialogue.txt').write_text(DIALOGUE, encoding='utf-8')
        (self.recs / 'sub' / '003-Unmarked.txt').write_bytes(
            'Plain text about the Odyssey.\r\nA bad byte: \xff.\r\n'.encode('latin-1'))
        (self.recs / '005-Odd.txt').write_bytes(ODD)
        # One long turn of Jason's (two passages), and accents.
        (self.recs / '006-Long.txt').write_text(
            '::' + '\n'.join(f'long line {i}' for i in range(70)) + '\n\nA café reply.\n',
            encoding='utf-8')
        self.db = str(base / 'index.sqlite')
        run('build', '--db', self.db, str(self.recs))

    def tearDown(self):
        self.tmp.cleanup()

    def search(self, *args):
        with redirect_stdout(StringIO()):
            return rs.search(self.db, *args)

    def test_line_numbers_match_the_file(self):
        rows = self.search('Heidegger')
        self.assertEqual([(r[0], r[1], r[3], r[4]) for r in rows],
                         [('011-04-Test_Dialogue', 'reply', 9, 9)])
        lines = DIALOGUE.split('\n')
        self.assertIn('Heidegger', lines[9 - 1])

    def test_who_filter(self):
        self.assertEqual({r[1] for r in self.search('Odyssey')},
                         {'jason', 'unmarked'})
        self.assertEqual([r[0] for r in self.search('Odyssey', 'jason')],
                         ['011-04-Test_Dialogue'])

    def test_case_and_words(self):
        # Matching ignores case and is by whole word: "half" is not "Hal".
        self.assertEqual(len(self.search('hal')), 2)
        rows = self.search('hal', None, None, r'\bHAL\b')
        self.assertEqual([(r[1], r[3]) for r in rows], [('jason', 1)])

    def test_multi_line_turn_is_one_passage(self):
        rows = self.search('"second line"', 'jason')
        self.assertEqual([(r[3], r[4]) for r in rows], [(6, 7)])

    def test_record_filter(self):
        self.assertEqual(len(self.search('Odyssey', None, '003-*')), 1)

    def test_files_table(self):
        con = sqlite3.connect(self.db)
        rows = dict((r[0], r[1:]) for r in con.execute(
            'SELECT record, sha256, lines, jason_turns, replaced FROM files'))
        data = (self.recs / '011-04-Test_Dialogue.txt').read_bytes()
        self.assertEqual(rows['011-04-Test_Dialogue'],
                         (sha256(data).hexdigest(), 10, 3, 0))
        self.assertEqual(rows['003-Unmarked'][1:], (2, 0, 1))
        # Lines as grep counts them; a literal U+FFFD is not a bad byte.
        expect = ODD.count(b'\n') + (not ODD.endswith(b'\n'))
        self.assertEqual(rows['005-Odd'][1:], (expect, 1, 1))

    def test_odd_line_breaks_keep_grep_line_numbers(self):
        for word in ('alpha', 'bravo', 'delta', 'foxtrot', 'hotel', 'india'):
            rows = self.search(word, None, '005-*')
            self.assertEqual(len(rows), 1, word)
            rec, who, turn, a, b, text, _ = rows[0]
            n = grep_line(ODD, word)
            lines = text.split('\n')
            self.assertIn(word, lines[n - a], word)

    def test_carriage_returns_are_not_kept(self):
        rows = self.search('Plain')
        self.assertNotIn('\r', rows[0][5])

    def test_rebuild_gives_the_same_index(self):
        def dump(db):
            con = sqlite3.connect(db)
            return (list(con.execute('SELECT record, sha256, bytes, lines FROM files ORDER BY record')),
                    list(con.execute('SELECT p.record, p.who, p.turn, p.first, p.last, x.text '
                                     'FROM parts p JOIN passages x ON x.rowid = p.id '
                                     'ORDER BY p.record, p.first')))
        first = dump(self.db)
        run('build', '--db', self.db, str(self.recs))
        self.assertEqual(dump(self.db), first)

    def test_limit(self):
        out = StringIO()
        with redirect_stdout(out):
            rows = rs.search(self.db, 'Odyssey', limit=1)
        self.assertEqual(len(rows), 2)
        self.assertIn('first 1 shown', out.getvalue())
        self.assertEqual(len([x for x in out.getvalue().splitlines()
                              if not x.startswith('--')]), 1)

    def test_bad_regex_and_non_index_are_reported(self):
        with self.assertRaises(SystemExit) as e:
            self.search('Odyssey', None, None, '(')
        self.assertIn('not a valid regular expression', str(e.exception))
        other = Path(self.tmp.name) / 'notes.md'
        other.write_text('not an index', encoding='utf-8')
        with self.assertRaises(SystemExit) as e:
            rs.search(str(other), 'x')
        self.assertIn('not a records index', str(e.exception))

    def test_search_does_not_write_and_handles_odd_paths(self):
        odd = Path(self.tmp.name) / 'idx#1 %41'
        odd.mkdir()
        db = str(odd / 'i.sqlite')
        run('build', '--db', db, str(self.recs))
        before = Path(db).read_bytes()
        with redirect_stdout(StringIO()):
            self.assertEqual(len(rs.search(db, 'Heidegger')), 1)
        self.assertEqual(Path(db).read_bytes(), before)
        self.assertEqual(sorted(p.name for p in odd.iterdir()), ['i.sqlite'])
        con = rs.connect(db)
        with self.assertRaises(sqlite3.OperationalError):
            con.execute('CREATE TABLE written (x)')

    def test_build_refuses_dangerous_index_paths(self):
        base = Path(self.tmp.name)
        record = self.recs / '011-04-Test_Dialogue.txt'
        kept = record.read_bytes()
        notes = base / 'notes.md'
        notes.write_text('keep me', encoding='utf-8')
        repo = base / 'repo'
        (repo / '.git').mkdir(parents=True)
        for db, why in ((record, '.txt'), (self.recs / 'i.sqlite', 'indexed folder'),
                        (notes, 'not a records index'), (repo / 'i.sqlite', 'Git checkout')):
            with self.assertRaises(SystemExit) as e:
                run('build', '--db', str(db), str(self.recs))
            self.assertIn(why, str(e.exception))
        self.assertEqual(record.read_bytes(), kept)
        self.assertEqual(notes.read_text(encoding='utf-8'), 'keep me')
        self.assertFalse((repo / 'i.sqlite').exists())

    def test_failed_build_keeps_the_old_index_and_leaves_nothing(self):
        before = Path(self.db).read_bytes()
        folder = sorted(Path(self.db).parent.iterdir())
        real = rs.read_lines

        def fail(p):
            if p.name == '005-Odd.txt':
                raise OSError('simulated failure while reading')
            return real(p)
        with mock.patch.object(rs, 'read_lines', fail), self.assertRaises(OSError):
            run('build', '--db', self.db, str(self.recs))
        self.assertEqual(Path(self.db).read_bytes(), before)
        self.assertEqual(sorted(Path(self.db).parent.iterdir()), folder)

    def test_index_is_readable_by_its_owner_only(self):
        self.assertEqual(stat.S_IMODE(os.stat(self.db).st_mode), 0o600)
        os.chmod(self.db, 0o644)
        run('build', '--db', self.db, str(self.recs))
        self.assertEqual(stat.S_IMODE(os.stat(self.db).st_mode), 0o600)

    def test_more_refusals(self):
        base = Path(self.tmp.name)
        cases = [
            (base / 'new.txt', 'could be a record'),
            (base / 'no' / 'such' / 'i.sqlite', 'no folder'),
            (self.recs / 'sub' / 'i.sqlite', 'indexed folder'),
        ]
        deep = base / 'repo' / 'a' / 'b'
        deep.mkdir(parents=True)
        (base / 'repo' / '.git').mkdir()
        cases.append((deep / 'i.sqlite', 'Git checkout'))
        other = base / 'other.sqlite'
        con = sqlite3.connect(other)
        con.execute('CREATE TABLE meta (key TEXT, value TEXT)')
        con.execute("INSERT INTO meta VALUES ('schema', '3')")
        con.commit()
        con.close()
        cases.append((other, 'not a records index'))
        almost = base / 'almost.sqlite'     # meta and files, but no passages
        con = sqlite3.connect(almost)
        con.execute('CREATE TABLE meta (key TEXT, value TEXT)')
        con.execute("INSERT INTO meta VALUES ('schema', '3')")
        con.execute('CREATE TABLE files (record TEXT)')
        con.commit()
        con.close()
        cases.append((almost, 'not a records index'))
        noschema = base / 'noschema.sqlite'   # all three tables, no schema row
        con = sqlite3.connect(noschema)
        con.execute('CREATE TABLE meta (key TEXT, value TEXT)')
        con.execute('CREATE TABLE files (record TEXT)')
        con.execute('CREATE TABLE passages (text TEXT)')
        con.commit()
        con.close()
        cases.append((noschema, 'not a records index'))
        worktree = base / 'worktree' / 'a'   # a .git file, as in a worktree or submodule
        worktree.mkdir(parents=True)
        (base / 'worktree' / '.git').write_text('gitdir: elsewhere\n', encoding='utf-8')
        cases.append((worktree / 'i.sqlite', 'Git checkout'))
        for db, why in cases:
            with self.assertRaises(SystemExit, msg=str(db)) as e:
                run('build', '--db', str(db), str(self.recs))
            self.assertIn(why, str(e.exception))

    def test_order_reply_filter_and_count_after_grep(self):
        self.assertEqual([(r[0], r[3]) for r in self.search('reply')],
                         [('005-Odd', 4), ('006-Long', 72),
                          ('011-04-Test_Dialogue', 3), ('011-04-Test_Dialogue', 9)])
        self.assertEqual([(r[1], r[3]) for r in self.search('second', 'reply')],
                         [('reply', 9)])
        out = StringIO()
        with redirect_stdout(out):
            rs.search(self.db, 'hal', grep=r'\bHAL\b')
        self.assertIn('-- 1 passage(s) in 1 record(s)', out.getvalue())

    def test_byte_order_mark_does_not_hide_a_mark(self):
        (self.recs / '007-Bom.txt').write_bytes(b'\xef\xbb\xbf::A turn after a BOM\n\nReply.\n')
        run('build', '--db', self.db, str(self.recs))
        rows = self.search('BOM', 'jason')
        self.assertEqual([(r[0], r[3]) for r in rows], [('007-Bom', 1)])
        self.assertNotIn('\ufeff', rows[0][5])

    def test_link_to_an_indexed_record_does_not_take_its_name(self):
        (self.recs / '009-99-Alias.txt').symlink_to('011-04-Test_Dialogue.txt')
        out = run('build', '--db', self.db, str(self.recs))
        self.assertIn('4 files', out)
        self.assertEqual([r[0] for r in self.search('Heidegger')], ['011-04-Test_Dialogue'])

    def test_link_that_sorts_after_the_record_does_not_take_its_name(self):
        (self.recs / 'zz-Alias.txt').symlink_to('011-04-Test_Dialogue.txt')
        out = run('build', '--db', self.db, str(self.recs))
        self.assertIn('4 files', out)
        self.assertEqual([r[0] for r in self.search('Heidegger')], ['011-04-Test_Dialogue'])

    def test_hidden_files_and_folders_are_skipped(self):
        (self.recs / '.Trash').mkdir()
        (self.recs / '.Trash' / '099-Deleted.txt').write_text('::Odyssey\n', encoding='utf-8')
        (self.recs / '._011-04-Test_Dialogue.txt').write_text('::Odyssey\n', encoding='utf-8')
        out = run('build', '--db', self.db, str(self.recs))
        self.assertIn('4 files', out)

    def test_grep_reads_the_whole_passage(self):
        (self.recs / '007-Wide.txt').write_text(
            '::Alpha ' + 'word ' * 100 + 'zebra.\n', encoding='utf-8')
        run('build', '--db', self.db, str(self.recs))
        self.assertEqual([r[0] for r in self.search('Alpha', None, None, 'zebra')], ['007-Wide'])

    def test_one_line_preface_before_a_mark(self):
        self.assertEqual(rs.turns(['A preface.', '::A turn.', '', 'A reply.']),
                         [('unmarked', 1, 1), ('jason', 2, 2), ('reply', 4, 4)])

    def test_count_line_counts_records(self):
        out = StringIO()
        with redirect_stdout(out):
            rs.search(self.db, 'reply')
        self.assertIn('-- 4 passage(s) in 3 record(s)', out.getvalue())

    def test_multi_line_turn_runs_to_the_next_mark_or_the_end(self):
        self.assertEqual(rs.turns(['::a', 'b', '::c', 'd']),
                         [('jason', 1, 2), ('jason', 3, 4)])

    def test_second_half_starts_at_line_31_of_the_piece(self):
        def cuts(*blanks):
            lines = [f'x{i}' for i in range(1, 81)]
            for n in blanks:
                lines[n - 1] = ''
            return [(a, b) for _, _, a, b in rs.passages(lines)]
        self.assertEqual(cuts(31, 61), [(1, 30), (32, 80)])
        self.assertEqual(cuts(30), [(1, 60), (61, 80)])

    def test_symbolic_link_is_cited_by_its_own_name(self):
        elsewhere = Path(self.tmp.name) / 'elsewhere'
        elsewhere.mkdir()
        (elsewhere / 'target-name.txt').write_text('::Linked turn\n', encoding='utf-8')
        (self.recs / '009-99-Link_Name.txt').symlink_to(elsewhere / 'target-name.txt')
        run('build', '--db', self.db, str(self.recs))
        self.assertEqual([r[0] for r in self.search('Linked')], ['009-99-Link_Name'])

    def test_overlapping_folders_index_each_file_once(self):
        out = run('build', '--db', self.db, str(self.recs), str(self.recs / 'sub'))
        self.assertIn('4 files', out)

    def test_long_turn_counts_once_and_accents_are_ignored(self):
        con = sqlite3.connect(self.db)
        (n,), = con.execute("SELECT jason_turns FROM files WHERE record = '006-Long'")
        self.assertEqual(n, 1)
        self.assertEqual(len(self.search('"long line"', 'jason')), 2)
        self.assertEqual(len(self.search('cafe')), 1)

    def test_full_and_limit_zero(self):
        out = StringIO()
        with redirect_stdout(out):
            rows = rs.search(self.db, 'Odyssey', limit=0, full=True)
        text = out.getvalue()
        self.assertEqual(text.count('== '), len(rows))
        self.assertIn('(jason, part 1 of the record)', text)

    def test_old_schema_is_refused_with_a_message(self):
        con = sqlite3.connect(self.db)
        con.execute("UPDATE meta SET value = '2' WHERE key = 'schema'")
        con.commit()
        con.close()
        with self.assertRaises(SystemExit) as e:
            self.search('Odyssey')
        self.assertIn('rebuild it', str(e.exception))

    def test_column_names_are_not_filters(self):
        # "first: question" must not silently filter on a hidden column.
        with self.assertRaises(SystemExit) as e:
            self.search('first: question')
        self.assertIn('double quotes', str(e.exception))
        self.assertEqual(len(self.search('"first: question"')), 1)

    def test_bad_query_is_reported(self):
        with self.assertRaises(SystemExit) as e:
            self.search('"unclosed')
        self.assertIn('query not understood', str(e.exception))
        self.assertIn('double quotes', str(e.exception))

    def test_duplicate_record_names_are_refused(self):
        (self.recs / 'sub' / '011-04-Test_Dialogue.txt').write_text('x', encoding='utf-8')
        with self.assertRaises(SystemExit) as e:
            run('build', '--db', self.db, str(self.recs))
        self.assertIn('same record name', str(e.exception))

    def test_command_line(self):
        tool = Path(rs.__file__)
        out = subprocess.run(
            [sys.executable, '-B', str(tool), 'search', '--db', self.db,
             'Odyssey', '--who', 'jason'],
            capture_output=True, text=True, check=True).stdout
        self.assertIn('011-04-Test_Dialogue 1 (jason): ', out)
        self.assertIn('[Odyssey]', out)
        self.assertIn('-- 1 passage(s) in 1 record(s)', out)
        listing = subprocess.run(
            [sys.executable, '-B', str(tool), 'files', '--db', self.db],
            capture_output=True, text=True, check=True).stdout
        self.assertIn('1 undecodable', listing)


if __name__ == '__main__':
    unittest.main(verbosity=1)
