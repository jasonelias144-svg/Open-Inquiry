import contextlib
import io
import json
import tempfile
import unittest
from unittest.mock import Mock
from pathlib import Path

from replay import render
from salon import Salon, POETS, Room, Charter, check_line, offer


class Seat:
    def __init__(self):
        self.i = 0

    def choose(self, prompt, question, options, rng):
        option = options[0]
        if "future poems?" in question:
            self.i += 1
            option = ["found a new room", "propose one change", "keep the charter"][
                (self.i - 1) % 3
            ]
        if "different rule" in question:
            option = "invent a rule in your own words"
        if "begin?" in question:
            option = "topic"
        return option, {"square": option}

    def speak(self, prompt, question, rng):
        if "constraint" in question:
            return "Let every line describe a sound."
        if "Name" in question:
            return "Copper Roof"
        if "subject" in question:
            return "Rain in an empty bandstand."
        if "line 1 of" in prompt:
            return "Copper gutters sing."
        if "line 2 of" in prompt:
            return "Who catches copper rain?"
        return "A copper bowl."


class SalonTest(unittest.TestCase):
    def test_charters(self):
        r = Room("R", "T", "poem", "Copper seal", Charter("couplet", "echo", 6))
        self.assertTrue(check_line(r, [], "Copper seal!"))
        self.assertTrue(check_line(r, ["A copper ring."], "Where is it?"))
        self.assertFalse(check_line(r, ["A copper ring."], "Copper tolls."))
        self.assertEqual(
            offer("\n“Light in a drawer”\npostscript"), "Light in a drawer"
        )
        r = Room("R", "T", "blank", "", Charter("couplet", "turn to a question", 6))
        self.assertTrue(check_line(r, ["Lift the latch."], "A door swings."))
        self.assertFalse(check_line(r, ["Lift the latch."], "Whose key turns?"))

    def test_page_delivery_and_old_records(self):
        room = Room("R", "Blank", "blank", "", Charter("couplet", "free", 16))
        for line in ("The answer is:", "I am DeepSeek, one of two poets."):
            self.assertFalse(check_line(room, [], line))
            self.assertTrue(check_line(room, [], line, "page"))
        self.assertFalse(check_line(room, [], "I am the crack in the bell.", "page"))
        with (
            tempfile.TemporaryDirectory() as temp,
            contextlib.redirect_stdout(io.StringIO()),
        ):
            path = Path(temp)
            Salon(path, {p: Seat() for p in POETS}).run(gatherings=3)
            a = render(path)
            data = [
                json.loads(l) for l in (path / "events.jsonl").read_text().splitlines()
            ]
            data[0].pop("delivery")
            (path / "events.jsonl").write_text(
                "".join(json.dumps(e) + "\n" for e in data)
            )
            self.assertEqual(a, render(path))

    def test_abandoned_poem_and_declined_change(self):
        seats = {p: Mock() for p in POETS}
        for seat in seats.values():
            seat.speak.return_value = ""

            def choose(prompt, question, options, rng):
                value = next(
                    (
                        s
                        for s in ("decline", "propose one change", "cap = 6")
                        if s in options
                    ),
                    options[0],
                )
                return value, {"square": value}

            seat.choose.side_effect = choose
        with (
            tempfile.TemporaryDirectory() as temp,
            contextlib.redirect_stdout(io.StringIO()),
        ):
            path = Path(temp)
            Salon(path, seats).run(gatherings=1)
            result = render(path)
            self.assertEqual(
                result["counts"],
                {
                    "rejected_offers": 3,
                    "unfinished after three offers": 1,
                    "votes_decline": 1,
                },
            )
            self.assertNotIn("DeepSeek / Qwen", (path / "anthology.md").read_text())

    def test_collector_only_accepts_matching_finished_output(self):
        from collect import verify

        with (
            tempfile.TemporaryDirectory() as temp,
            contextlib.redirect_stdout(io.StringIO()),
        ):
            folder = Path(temp)
            Salon(folder, {p: Seat() for p in POETS}).run(gatherings=2)
            self.assertEqual(render(folder), verify(folder))
            (folder / "anthology.md").write_text("different")
            with self.assertRaises(ValueError):
                verify(folder)
            self.assertEqual((folder / "anthology.md").read_text(), "different")

    def test_founding_vote_and_replay(self):
        with (
            tempfile.TemporaryDirectory() as temp,
            contextlib.redirect_stdout(io.StringIO()),
        ):
            path = Path(temp)
            Salon(path, {p: Seat() for p in POETS}).run(gatherings=15)
            result = render(path)
            self.assertGreater(result["counts"]["rooms_founded"], 0)
            self.assertGreater(result["counts"]["votes_adopt"], 0)
            events = [
                json.loads(x) for x in (path / "events.jsonl").read_text().splitlines()
            ]
            self.assertTrue(
                any(e["kind"] == "begin" and int(e["room"][1:]) > 6 for e in events)
            )
            edited = next(e for e in events if e["kind"] == "line")
            edited["line"] = "Not the recorded line."
            (path / "events.jsonl").write_text(
                "".join(json.dumps(e) + "\n" for e in events)
            )
            with self.assertRaises(ValueError):
                render(path)


if __name__ == "__main__":
    unittest.main()
