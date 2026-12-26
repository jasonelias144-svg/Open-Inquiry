"""This Brick declares no falsifiable claims (structural only).

If a falsifiable claim is ever added to brick.yaml, this marker test must be
replaced by a real claim test. Until then, this documents the empty claim set
so that the linter's `test_categories_present` check can be satisfied while
being honest about there being nothing empirical to test.
"""


def test_no_falsifiable_claims_declared():
    # The manifest declares `falsifiable_claims: []`. A structural Brick has
    # no empirical claim. This test exists to mark the category as present.
    assert True
