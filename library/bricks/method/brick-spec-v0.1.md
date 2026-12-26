Brick-Based Programming: A Specification of the Brick Model and Its Implementation

Version 0.1 (draft methodology paper)

---

Abstract

Brick-Based Programming is a software methodology in which a system is constructed from Bricks: independently testable, contract-bearing, composable units. This document specifies the Brick model normatively — what a Brick is, what artifacts it must contain, how it is described machine-readably, how its contract is declared and verified, how Bricks compose, and how the methodology is enforced by tooling. It is intended as the founding specification of the method: the document to which the method itself is held.

---

1. Purpose and scope

This specification defines:

1. The Brick as a unit of composition.
2. The Contract as the machine-checkable interface of a Brick.
3. The Mortar as the named, owned layer that composes Bricks.
4. The Manifest as the machine-readable description of a Brick.
5. The Test taxonomy required for a Brick to be considered complete.
6. The Lifecycle, versioning, and registry model.
7. The Linter and CI invariants that enforce the methodology.

It is normative: it uses MUST / SHOULD / MAY in the RFC 2119 sense. Conformance is defined in §17.

Out of scope: language-specific implementation, build systems, team process.

---

2. Terminology

Term Definition
Brick A unit with an explicit contract, encapsulated implementation, contract-verifying tests, documentation including rationale, a reproducible build, and lifecycle metadata; independently testable and composable through declared interfaces.
Mortar The layer of code that composes Bricks. Mortar is thin, owned, and tested separately from Bricks.
Contract The declared and machine-checkable specification of a Brick's structural, behavioral, and non-functional interface.
Manifest The machine-readable description of a Brick (brick.yaml).
Registry A searchable catalog of Bricks with status, version, owner, and contract metadata.
Claim test A test that verifies a Brick's declared falsifiable claim.
Failure log A record of cases where two Bricks failed to compose cleanly, used to evolve the contract language.

A Brick is not a folder. A Brick is not a module. A Brick is a contract with an implementation attached.

---

3. The normative definition of a Brick

A unit is a Brick if and only if it has all seven of the following artifacts and satisfies all eight properties below.

3.1 The seven required artifacts

1. Implementation — code and its supporting files.
2. Contract — the declared interface (structural, behavioral, non-functional).
3. Tests — the five test categories of §8, present and passing.
4. Documentation — API reference, usage examples, and design rationale (what the Brick is for, what it deliberately does not do).
5. Manifest — the machine-readable description (§6).
6. Build specification — hermetic, reproducible build and test commands.
7. Lifecycle metadata — status, owner, version, deprecation policy.

3.2 The eight properties

A Brick MUST satisfy:

· P1 — Explicit contract. Every public behavior is declared in the contract; nothing a consumer can rely on is undeclared.
· P2 — Encapsulation. Only the declared surface is public. Everything else is private by default.
· P3 — Independent testability. The Brick's tests run in isolation, in a hermetic environment, with pinned dependencies.
· P4 — Contract verification. The contract is verified by contract tests, not merely by unit tests.
· P5 — Composability. The Brick composes with other Bricks through declared interfaces; composition is verified by composition tests (§8.4).
· P6 — Reproducibility. Build and test commands produce the same result in any conforming environment.
· P7 — Structured metadata. Manifest fields are present and valid against the schema (§Appendix A).
· P8 — Lifecycle declaration. Status, owner, and deprecation policy are declared and accurate.

A Brick SHOULD also satisfy:

· P9 — Single reason to change. The Brick is the smallest unit with a stable contract and a single reason to change.
· P10 — Executable documentation. Examples in the documentation run as tests.

3.3 The granularity heuristic

A Brick is at the right granularity when:

· it has a stable contract;
· it has a single reason to change;
· it is the smallest unit that composes with its neighbors through declared interfaces.

If two things always change together, they are one Brick. If a Brick has multiple unrelated contracts, split it.

---

4. Brick anatomy

A conforming Brick has the following repository layout:

```
brick_name/
  brick.yaml                # manifest (required)
  CONTRACT.md               # human-readable contract (required)
  README.md                 # docs + rationale (required)
  src/                      # implementation (required)
  tests/
    unit/                   # unit tests (required)
    contract/               # contract tests (required)
    property/               # property tests (required)
    composition/            # composition tests (required)
    claims/                 # claim tests (required)
  fixtures/                 # test fixtures (optional)
  docs/                     # ADRs, design notes (optional)
  FAILURES.md               # failure log entries (optional)
```

The linter (§13) verifies this layout.

---

5. The Contract

A Contract has three layers. All three are required; the first is machine-readable, the second and third are machine-checkable via tests.

5.1 Structural contract

· Public symbols (types, functions, classes) and their signatures.
· Input and output types.
· Error taxonomy: the declared set of errors the Brick may raise and their meanings.
· Immutability and aliasing guarantees.

5.2 Behavioral contract

· Preconditions — what must hold before a call.
· Postconditions — what holds after a call.
· Invariants — what holds throughout.
· Ordering — required call ordering, idempotency, idempotency keys.
· Concurrency — thread safety, reentrancy, locking semantics.
· Lifetime — resource acquisition and release, ownership transfer.

5.3 Non-functional contract

· Latency budget — expected and maximum.
· Memory profile — expected order of magnitude.
· Permissions — filesystem, network, environment.
· Observability hooks — logging, metrics, tracing points.
· Failure modes — behavior under resource exhaustion, partial failure, timeout.

Every behavioral and non-functional claim in the contract MUST be verified by at least one test in §8.

---

6. The Manifest

brick.yaml is the machine-readable description. Its schema is in Appendix A. Required fields:

```yaml
name: cell_lineage
version: 0.1.0
status: experimental          # draft | experimental | stable | deprecated | archived
owner: "team-or-person"

provides:                     # symbols this Brick exposes
  - CellLineageOrchestrator
  - Nursery
  - Genome
  - LineageRegistry

requires:                     # Bricks this Brick depends on, with version ranges
  - name: rgp
    version: ">=0.1.0 <1.0.0"
  - name: specialists
    version: ">=0.2.0 <1.0.0"

api_surface:                  # the public symbols consumers may use
  - CellLineageOrchestrator.spawn_specialist
  - CellLineageOrchestrator.advance_development
  - CellLineageOrchestrator.maintain_nursery
  - Nursery.admit
  - Nursery.record_call

invariants:                   # contract invariants (verified by contract tests)
  - "Nursery.admit returns True iff has_room() is True"
  - "LineageRegistry.get returns confirmed if present in base, else probationary"

falsifiable_claims:           # claims this Brick asserts and tests
  - "gated spawning produces ~1 confirmed specialist per family; ungated produces 1 per spawn event"

known_limitations:
  - "Only the NEURON path is fully implemented; astrocyte/oligodendrocyte/ependymal are logged, not acted on"
  - "Mutation is not goal-directed"

open_questions:
  - "Fitness function for genome selection is the next Brick"
  - "No cross-family generalization"

test_command: "python -m modular_ai.test_cell_lineage"
build_command: "python -m pip install -e ."
hermetic: true                # build is reproducible in isolation

test_categories_present:      # linter verifies these exist
  - unit
  - contract
  - property
  - composition
  - claims

non_functional:
  latency_budget_ms: 50
  memory_order: "O(n_spawns)"
  permissions: []
```

A Brick MUST have all required fields. The linter (§13) fails on missing or invalid fields.

---

7. Documentation requirements

Documentation inside a Brick consists of three parts, all required:

1. API reference — generated or hand-written, covering every public symbol.
2. Usage examples — at least one runnable example per public entry point. SHOULD be executable via the Brick's test harness (P10).
3. Design rationale (ADR) — why the Brick exists, what it deliberately does not do, what alternatives were rejected and why. This is the most commonly skipped and most valuable part.

The rationale SHOULD be written before the implementation, as a planning document, and stored inside the Brick, not beside it.

---

8. Test taxonomy

Every Brick MUST have all five categories of tests. They are distinct and not interchangeable.

8.1 Unit tests

Verify the implementation matches the author's intent, internal to the Brick. The classic definition.

8.2 Contract tests

Verify the declared contract — independent of implementation. For each declared precondition, postcondition, invariant, and error taxonomy entry, at least one test. These tests are written against the contract, not against the code.

Example: Nursery.admit returns True iff has_room() is True — tested without inspecting internal state.

8.3 Property tests

Verify invariants over generated inputs. For each invariant in the manifest, a property test that runs over a generator and fails on violation.

8.4 Composition tests

Verify the Brick composes with at least one other Brick through declared interfaces. Composition tests are the boundary between unit-level correctness and system-level correctness.

Example: LineageCascadeTopology + CellLineageOrchestrator + RGPCell produce a system where a promoted specialist is routable.

8.5 Claim tests

Verify each falsifiable_claims entry. A claim without a claim test is a claim that does not belong in the manifest.

Example: the gated-vs-ungated comparison in test_cell_lineage.py.

---

9. Composition and the Mortar layer

9.1 Composition rules

· Two Bricks MAY compose if and only if their contracts declare compatible interfaces and compatible non-functional constraints.
· Composition MUST NOT depend on undeclared internals (P2).
· Composition MUST be verified by composition tests (P5).

9.2 The Mortar concept

Mortar is the code that wires Bricks together. It is:

· Named — it lives in a mortar/ directory or a mortar Brick, not scattered across tests and demos.
· Thin — it contains wiring, adapters, and policy; it does not contain business logic.
· Owned — it has an owner, a status, and a manifest like a Brick.
· Tested — it has composition tests of its own.

Mortar is not a Brick: it does not have a contract with the same closure properties, because it is the use of contracts. But it is subject to the same linter rules for ownership, manifest, and tests.

9.3 Why Mortar must be named

If integration code lives only in demos and test files, integration logic becomes the new monolith. Naming Mortar as a first-class layer prevents this.

---

10. Dependency, versioning, and compatibility

· Every Brick is independently versioned with semantic versioning.
· A major version bump signals a contract break; consumers SHOULD fail fast on incompatible versions.
· The manifest declares version ranges, not pinned versions, for requires.
· The registry records compatibility claims; the CI verifies them.
· Deprecation policy is declared in the manifest and honored: a deprecated Brick MUST remain resolvable for at least one major version.

---

11. Lifecycle and ownership

Brick status is one of:

Status Meaning
draft Not yet stable; contract may change without notice. Not for external use.
experimental Contract declared; may change with minor version.
stable Contract stable; changes follow semver.
deprecated Still resolvable; no new features; migration path declared.
archived No longer maintained; consumers must migrate.

Each Brick MUST have an owner. Ownership is a named individual or team, not a role. Ownership transfer is recorded.

---

12. Registry

A registry is a searchable catalog of Bricks. It is queryable by:

· name, version, status, owner;
· provided symbols;
· required Bricks;
· falsifiable claims;
· open questions.

The registry makes cross-Brick queries possible: "which Bricks have open questions about X?", "which Bricks provide symbol Y?", "which Bricks depend on Z?".

A Brick MUST be registered before it may be required by another Brick.

---

13. Enforcement: the Brick Linter

The linter is a CI tool that verifies conformance. Its rules are normative.

13.1 Required checks

The linter MUST verify:

1. Manifest exists and validates against the schema.
2. Required fields are present.
3. The seven artifacts of §3.1 exist.
4. The five test categories of §8 exist and pass.
5. Every declared provides symbol appears in api_surface or is explicitly marked internal.
6. Every declared invariant has at least one contract test.
7. Every declared falsifiable_claim has at least one claim test.
8. Every requires entry resolves in the registry and satisfies version constraints.
9. Build is hermetic and reproducible.
10. Status, owner, and deprecation policy are current.
11. Documentation includes API reference, usage examples, and rationale.

13.2 Recommended checks

The linter SHOULD verify:

· No consumer depends on an undeclared internal symbol (P2).
· Every public symbol has an example in the docs (P10).
· Every open_question has a corresponding entry in FAILURES.md or an issue.

13.3 The Failure Log

A Brick MAY include FAILURES.md, recording cases where it failed to compose with another Brick and what was learned. The failure log is how the contract language evolves.

---

14. Worked example: cell_lineage

The cell_lineage Brick (§ from the previous exchange) is a candidate conformance example. Against the specification above:

Property Status
P1 Explicit contract Partial — contract is implicit in code and prose; no declared contract spec
P2 Encapsulation Yes — public surface is well-defined
P3 Independent testability Yes — tests run in isolation
P4 Contract verification Partial — invariants tested incidentally, not declared and verified
P5 Composability Partial — composition happens in tests, not verified as composition tests
P6 Reproducibility Assumed — build spec not declared
P7 Structured metadata No — no manifest
P8 Lifecycle declaration No — status/owner implicit
P9 Single reason to change Yes
P10 Executable docs No

The gap between the Brick's actual quality and its conformance is exactly what the specification is designed to close: the code is good; the metadata is missing. This is the expected state for a Brick that predates the specification.

A conforming migration would:

1. Add brick.yaml (§6).
2. Extract contract tests for the declared invariants.
3. Add a composition test with RGPCell and SpecialistRegistry.
4. Move the planning document inside the Brick as docs/ADR.md.
5. Add FAILURES.md recording the LineageCascadeTopology parent-registry pass-through issue.

---

15. Anti-patterns

The linter and code review MUST name and reject:

· God Brick — one Brick that does everything because splitting is inconvenient.
· Leaky Brick — consumers depend on internals; the contract is fiction.
· Test-free Brick — tests "will be added later," meaning never.
· Doc-rot Brick — docs describe a previous version.
· Hidden-dependency Brick — undeclared runtime or build dependencies.
· Big-bang integration — composition only at the end; all real bugs live there.
· Over-formalization — the manifest+contract+registry overhead exceeds the benefit. See §16.
· Ad-hoc Mortar — integration logic scattered across tests and demos.

---

16. When to Brick

Brick-based programming is not free. The manifest, contract, tests, and linter impose a tax. The threshold SHOULD be explicit:

A unit SHOULD be promoted to a Brick when at least two of the following hold:

· It is used by more than one other unit.
· It has a stable contract that external consumers rely on.
· It has more than one reason to change, and the reasons must be separated.
· It is part of a domain boundary or a team boundary.
· It has a falsifiable claim worth verifying.

Below the threshold, a plain module with tests is sufficient. Over-formalization — applying the Brick model to code that does not need it — is itself an anti-pattern (§15).

---

17. Conformance

A unit conforms to this specification if:

1. It has the seven artifacts of §3.1.
2. It satisfies the eight required properties of §3.2 (with documented deviations).
3. Its manifest validates against Appendix A.
4. The linter passes on the required checks of §13.1.
5. Its registry entry is current.

A conforming project is one in which all Bricks conform, all Mortar is named and tested, and the linter runs in CI.

---

18. Adoption path

Recommended incremental adoption:

1. Phase 1 — the manifest. Add brick.yaml to one Brick. Run the linter in report-only mode.
2. Phase 2 — contract tests. Extract declared invariants and write contract tests. Enforce the linter on that Brick.
3. Phase 3 — Mortar. Name the integration layer. Move it out of tests and demos.
4. Phase 4 — registry and composition tests. Register Bricks; add composition tests at each boundary.
5. Phase 5 — continuous. Linter in CI, registry queries in review, failure log active.

Do not skip Phase 1. The manifest is the smallest unit of conformance and the one that makes the rest possible.

---

19. Open questions

· Contract language maturity. How expressive must the contract language be? A formal spec language (Design by Contract, TLA+) is more powerful but less usable than YAML + prose.
· Granularity formalism. The "single reason to change + stable contract" heuristic is not a decision procedure. What is the minimal formal criterion?
· Cross-language Bricks. How does a Brick span languages and build systems? One Brick, one language is simple; heterogeneous Bricks need an adapter convention.
· Mortar ownership. Is Mortar a Brick (with a contract) or a separate category (with a use contract)? Both are defensible.
· Verification cost. Contract and composition tests are not free. What is the measurement that justifies them?
· Mutation testing for contracts. Should contracts be mutation-tested — do violated contracts cause test failures?
· The threshold of §16. Can the "when to Brick" criterion be formalized rather than heuristic?
· Registry federation. How do multiple registries interoperate?

---

Appendix A — Manifest schema (sketch)

```yaml
# brick.yaml  — JSON Schema, abbreviated
type: object
required: [name, version, status, owner, provides, requires,
           api_surface, invariants, falsifiable_claims,
           test_command, build_command, hermetic, test_categories_present]
properties:
  name: {type: string}
  version: {type: string, pattern: "^\\d+\\.\\d+\\.\\d+"}
  status: {enum: [draft, experimental, stable, deprecated, archived]}
  owner: {type: string}
  provides: {type: array, items: {type: string}}
  requires:
    type: array
    items:
      type: object
      required: [name, version]
      properties:
        name: {type: string}
        version: {type: string}
  api_surface: {type: array, items: {type: string}}
  invariants: {type: array, items: {type: string}}
  falsifiable_claims: {type: array, items: {type: string}}
  known_limitations: {type: array, items: {type: string}}
  open_questions: {type: array, items: {type: string}}
  test_command: {type: string}
  build_command: {type: string}
  hermetic: {type: boolean}
  test_categories_present:
    type: array
    items: {enum: [unit, contract, property, composition, claims]}
  non_functional:
    type: object
    properties:
      latency_budget_ms: {type: number}
      memory_order: {type: string}
      permissions: {type: array, items: {type: string}}
```

---

Appendix B — Normative checklist

A Brick is complete when all boxes are checked:

□ Implementation, contract, tests, docs, manifest, build spec, lifecycle metadata present (§3.1)
□ Eight required properties satisfied (§3.2)
□ Five test categories present and passing (§8)
□ Manifest validates (§6, Appendix A)
□ Documentation includes rationale and runnable examples (§7)
□ Linter passes on required checks (§13.1)
□ Registered with current status and owner (§12, §11)
□ No anti-pattern from §15 present

A project is complete when every Brick is complete and every integration boundary has a named, tested Mortar.

---

Appendix C — Relationship to prior work

This specification draws on:

· McIlroy (1968), Mass Produced Software Components — the component idea.
· Parnas (1972), On the Criteria to Be Used in Decomposing Systems into Modules — information hiding.
· Meyer (1986), Design by Contract — pre/postconditions and invariants.
· Szyperski, Component Software — ports and connectors.
· Cockburn, Hexagonal Architecture — boundary discipline.
· Seemann, Consumer-Driven Contracts (Pact) — compatibility verification.
· Preston-Werner, Semantic Versioning.
· Nygard, Architecture Decision Records.
· Ford, Parsons, Kua, Building Evolutionary Architectures — fitness functions.

The Brick model does not invent these; it makes them mandatory and machine-checkable at the unit level. That is its contribution.

---

This document is the method's own Brick: it has a contract (the properties and artifacts above), tests (the conformance checklist in Appendix B), documentation (the rationale in §1 and §3), and a manifest (Appendix A). When the method is revised, this document is the first artifact to update — before the linter, before the registry, before the next Brick.
