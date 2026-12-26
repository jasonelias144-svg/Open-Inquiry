import random
from experiment import Example, generate_dataset, CONTENT_BY_CID_AND_LANG
from experiment.data import LANG_OF, CID_OF


def test_generate_dataset_size():
    ds = generate_dataset(100, seed=0)
    assert len(ds) == 100


def test_generate_dataset_deterministic():
    ds1 = generate_dataset(50, seed=42)
    ds2 = generate_dataset(50, seed=42)
    assert [e.input_ids for e in ds1] == [e.input_ids for e in ds2]
    assert [e.target for e in ds1] == [e.target for e in ds2]


def test_target_lang_matches_ctrl_lang():
    ds = generate_dataset(200, seed=0, matched_prob=0.5)
    for e in ds:
        assert LANG_OF[e.target] == e.ctrl_lang


def test_target_cid_is_next():
    """target cid = (content_0.cid + 1) % 4."""
    ds = generate_dataset(200, seed=0)
    for e in ds:
        content_0 = e.input_ids[1]  # position 1 is content_0
        assert CID_OF[e.target] == (CID_OF[content_0] + 1) % 4


def test_matched_prob_1_all_matched():
    ds = generate_dataset(200, seed=0, matched_prob=1.0)
    for e in ds:
        assert e.content_lang == e.ctrl_lang


def test_matched_prob_0_all_mismatched():
    ds = generate_dataset(200, seed=0, matched_prob=0.0)
    for e in ds:
        assert e.content_lang != e.ctrl_lang


def test_matched_prob_controls_ratio():
    ds = generate_dataset(1000, seed=0, matched_prob=0.3)
    n_matched = sum(1 for e in ds if e.content_lang == e.ctrl_lang)
    # Expect roughly 30% matched, allow tolerance
    assert 200 < n_matched < 400


def test_example_validation():
    import pytest
    # Wrong target lang
    with pytest.raises(ValueError):
        Example(
            input_ids=(1, 10, 11, 12, 3, 30, 3),
            kind=("content", "content", "content", "content",
                  "content", "control", "content"),
            target=20,           # target is FR but ctrl_lang is 0 (EN)
            content_lang=0,
            ctrl_lang=0,
        )


def test_generate_dataset_invalid_params():
    import pytest
    with pytest.raises(ValueError):
        generate_dataset(0, seed=0)
    with pytest.raises(ValueError):
        generate_dataset(10, seed=0, matched_prob=1.5)
