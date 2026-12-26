# Failure log

## F1 — Composition test now needs sibling-Brick import

Brick 1's composition test was forward-looking (a mock). Brick 2's composition
test imports Brick 1 for real. This requires `pythonpath` to include the
sibling source directory. Convention established:

```toml
[tool.pytest.ini_options]
pythonpath = ["src", "../tokens/src"]
```

Methodology implication: §4 (brick anatomy) should specify a default
pythonpath convention for sibling Bricks in a monorepo layout. Without
this, composition tests are a per-project setup.

F2 — First claim test that could actually fail

Brick 1 had zero falsifiable claims. Brick 2 has one. The claim test
(test_positional_injectivity.py) is real: it computes pairwise distances
between all positional encodings and asserts none are within 1e-6 of each
other. If the sinusoidal formula were wrong (e.g., wrong div_term exponent),
this test would fail.

Methodology observation: A claim test is more useful than it looks.
Writing it forced specifying the exact numerical threshold (1e-6) and the
exact position range ([0, max_len)). "Verify injectivity" is not enough;
"verify no two encodings are within 1e-6 for max_len=100" is.

F3 — torch is a heavy dependency and adds to hermetic

The Brick declares torch >= 2.0.0 in requires. Torch is ~2GB installed.
"hermetic build" from §3.2 P6 says "build and test commands produce the same
result in any conforming environment" — that's true for torch but the
environment itself is heavy.

Methodology implication: §3.2 P6 should note that hermetic is about
reproducibility, not lightweightness. A torch Brick can be hermetic.
The manifest's requires field is the place to declare the weight.

