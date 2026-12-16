import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from restore_window import restore  # noqa: E402

REC = ("::older window\n\n\nkept as is\n\n\n"
       "::question\n\n\nThe bound is mu(d) for every d.\n\n\n"
       "::an edited prompt\n\n\nkept too\n\n\n"
       "::failed one\n\n\n\n\n"
       "::\n\n")
SHARE = [{"user": "question", "response": "The bound is $\\mu(d)$ for every $d$."},
         {"user": "failed one", "response": "Something went wrong."},
         {"user": "a turn the copy left out", "response": "inserted"}]


def test_restores_turn_by_turn():
    new, report = restore(REC, SHARE)
    verdicts = [r[2] for r in report]
    assert verdicts == ["kept: not in share", "replaced", "kept: not in share", "filled", "inserted"]
    assert new.startswith("::older window\n\n\nkept as is\n\n\n")
    assert "$\\mu(d)$" in new and "::an edited prompt\n\n\nkept too\n\n\n" in new
    assert "::failed one\n\n\nSomething went wrong.\n\n\n" in new
    assert new.endswith("::a turn the copy left out\n\n\ninserted\n\n\n::\n\n")


def test_a_different_answer_is_kept():
    share = [{"user": "question", "response": "An entirely different answer, drafted again."}]
    new, report = restore(REC, share)
    assert "The bound is mu(d) for every d." in new
    assert [r[2] for r in report if r[1] is not None] == ["kept: differs"]


def test_is_idempotent():
    once, _ = restore(REC, SHARE)
    twice, _ = restore(once, SHARE)
    assert once == twice
