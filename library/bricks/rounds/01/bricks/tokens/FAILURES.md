# Failure log

Cases where composition or conformance did not go cleanly, recorded so the
methodology can learn from them.

## F1 — Composition test category on a foundation Brick

The methodology (§8.4) requires composition tests between two or more Bricks.
`tokens` is the first Brick in the project; no other Brick exists to compose
with yet. Options considered:

1. Skip composition tests. Violates the conformance checklist.
2. Defer composition tests until Brick 2 exists. Violates "present and passing".
3. Write a forward-looking composition test with a mock consumer that models
   the expected interface of Brick 2 (embeddings).

Chosen: option 3. The composition test in `tests/composition/` constructs a
minimal mock embedding table of size `vocab.size()` and verifies that
`encode()` output can index into it. This exercises the exact contract Brick 2
will rely on, without requiring Brick 2 to exist yet.

**Methodology implication:** The spec should acknowledge that the first Brick
in a project may need a "forward-looking composition test" pattern — a
composition test against a declared mock, with a note that real composition
tests will replace it when the next Brick lands. Without this, the first Brick
cannot conform.

## F2 — `src/tokens/` nesting not explicitly in the spec

Spec §4 shows `src/` as the implementation directory but does not specify
whether the package name is `src` (flat layout, `import src`) or
`src/<name>/` (src layout, `import <name>`). The Brick uses **src layout**:
`src/tokens/__init__.py` etc., with `packages.find = where = ["src"]` in the
manifest's build spec, and `pythonpath = ["src"]` in the pytest config so tests
run without installation.

This convention should be added to §4 of the methodology as the canonical
layout.

## F3 — `Token` metadata validation is behavioral, not structural

`Token` is a frozen dataclass. The "kind/metadata consistency" check is in
`__post_init__` and raises `ValueError`. This means a `Token` can be *created*
with invalid metadata — it just raises. There is no static-type enforcement.

If the experiment later uses mypy or pyright with `TypedDict` or `Literal` kinds,
this could become a type-level guarantee. For now, it is a runtime check and
is verified by unit tests.

**Methodology implication:** The contract distinguishes structural (type-level)
from behavioral (runtime) properties. P1 (explicit contract) is satisfied by
`CONTRACT.md`; P4 (contract verification) is satisfied by tests. But static
checking is not part of the current contract language. This is an open
question (§19 of the spec) — should the contract language eventually support
static verification, or is runtime verification enough?

## F4 — `test_categories_present` includes `claims` even though no claims exist

`falsifiable_claims: []` in the manifest, but `test_categories_present` must
include `claims` to satisfy the linter's check that the directory exists. A
marker test in `tests/claims/test_no_claims.py` documents the empty claim set.

**Methodology implication:** The linter's rule "every declared falsifiable
claim has at least one claim test" is satisfied by zero claims. The rule
"test categories present" is satisfied by a directory with a marker test. This
works, but is a bit awkward — a cleaner rule might be "the `claims` category
is only required if `falsifiable_claims` is non-empty." Worth revisiting.
