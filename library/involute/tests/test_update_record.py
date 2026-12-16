import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from update_record import TERMINATOR, update  # noqa: E402

OLD = "::first question\n\n\nold answer\n\n\n::second question\n\n\nanswer without formulas\n\n\n::\n\n"


def test_replaces_the_window_from_its_first_turn():
    turns = [{"user": "second question", "response": "answer with $x^2$"}]
    new = update(OLD, turns)
    assert new == "::first question\n\n\nold answer\n\n\n::second question\n\n\nanswer with $x^2$\n\n\n" + TERMINATOR


def test_is_idempotent():
    turns = [{"user": "second question", "response": "a"}, {"user": "third", "response": "b"}]
    once = update(OLD, turns)
    assert update(once, turns) == once


def test_appends_a_new_window():
    turns = [{"user": "a new window", "response": "fresh"}]
    new = update(OLD, turns)
    assert new.startswith(OLD[: -len(TERMINATOR)])
    assert new.endswith("::a new window\n\n\nfresh\n\n\n" + TERMINATOR)


def test_matches_despite_spacing():
    turns = [{"user": "second   question ", "response": "z"}]
    assert "answer without formulas" not in update(OLD, turns)


def test_last_occurrence_is_cut():
    rec = "::same\n\n\none\n\n\n::same\n\n\ntwo\n\n\n::\n\n"
    new = update(rec, [{"user": "same", "response": "three"}])
    assert new == "::same\n\n\none\n\n\n::same\n\n\nthree\n\n\n" + TERMINATOR


def test_an_older_turn_with_the_same_words_is_not_cut():
    rec = ("::Show the next tile\n\n\nan old answer\n\n\n"
           "::another question\n\n\nkept\n\n\n::part 1 of a new answer\n\n\nnew\n\n\n::\n\n")
    new = update(rec, [{"user": "Show the next tile", "response": "part 2"}])
    assert new == rec[: -len(TERMINATOR)] + "::Show the next tile\n\n\npart 2\n\n\n" + TERMINATOR
