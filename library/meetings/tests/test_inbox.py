"""Exercise the parser and the GitHub adapter without contacting a service."""
from pathlib import Path
import unittest
from unittest.mock import patch

from tools import inbox


class HandoffTests(unittest.TestCase):
    def test_example(self):
        example = Path(__file__).resolve().parents[1] / "examples" / "meeting.md"
        self.assertEqual(inbox.handoff(example.read_text(encoding="utf-8")),
                         "The reviewer should check what happens at the circular seam.\n"
                         "  Try the closed intervals [8, 12] and [2, 4] on a circle of ten ticks.\n"
                         "  Record the shared tick before changing the checker.")

    def test_handoff_is_metadata(self):
        self.assertEqual(inbox.handoff("## Debate\n- **Next handoff** no"), "")
        self.assertEqual(inbox.handoff("* **Next handoff:** yes\n- Other"), "yes")
        self.assertEqual(inbox.handoff("- **NEXT HANDOFF**: yes\n\n  two\n## Text"),
                         "yes\n\n  two")

    @patch.object(inbox, "api")
    @patch.object(inbox, "rows")
    def test_fetch_at_reviewed_revision(self, rows, api):
        pr = {"number": 1, "head": {"ref": "meeting/01", "sha": "abc1234"}}
        rows.return_value = [
            {"filename": "minutes/01-hidden.md", "status": "removed"},
            {"filename": "minutes/01-test case.md", "status": "added"},
        ]
        api.return_value = "- **Next handoff** check"
        self.assertEqual(inbox.meeting_handoff("example/demo", pr), "check")
        self.assertEqual(api.call_args.args[1],
                         "contents/minutes/01-test%20case.md?ref=abc1234")

    @patch.object(inbox, "api")
    @patch.object(inbox, "rows")
    def test_ambiguous_minutes(self, rows, api):
        pr = {"number": 2, "head": {"ref": "meeting/02", "sha": "abc1234"}}
        rows.return_value = [
            {"filename": "minutes/02-a.md", "status": "added"},
            {"filename": "minutes/02-b.md", "status": "added"},
        ]
        self.assertIn("could not identify", inbox.meeting_handoff("example/demo", pr))
        api.assert_not_called()


if __name__ == "__main__":
    unittest.main()
