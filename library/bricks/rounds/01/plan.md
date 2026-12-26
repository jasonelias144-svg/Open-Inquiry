Yes — this is the right test. A small control-gated typed-transformer is a good candidate because:

· The architectural claim is small and falsifiable ("typed edges + control gate eliminate language drift"), so the experiment can actually settle something.
· The five Bricks map cleanly to the architectural components we discussed (tokens → embeddings → typed attention → control gate → assembled model).
· The baseline comparison is built in (untyped vs typed+gated on the same synthetic task), so the claim has a natural control.
· It's small enough to iterate on (d_model ≈ 64, 2–3 layers, character/small-word vocab, CPU training in minutes) but large enough that the phenomenon can actually appear.

Below is the map. I'm treating this as the first real application of the methodology, so I'm also flagging where the methodology is under-specified — those gaps are part of what the experiment tests.

---

1. Project-level falsifiable claim (the north star)

Before the Bricks, state the claim the whole project exists to test:

Claim C0. On a synthetic language-controlled generation task, an architecture with a typed-attention firewall and a control gate produces output language that is invariant to input content language (accuracy ≥ 95% on output-language ID regardless of input language). An otherwise-identical untyped baseline drifts toward the input language when input language ≠ control language (accuracy drops ≥ 25 percentage points).

Every Brick exists to make some piece of C0 testable or to serve a piece of C0. If a Brick does not serve C0, question why it exists.

---

2. The five Bricks

Dependency order. Each Brick is listed with its purpose, contract sketch, API surface, test duties, claim, dependencies, and rough size. The detailed manifests will be written when we start each Brick.

Brick 1 — tokens

Purpose. Vocabulary, encoding, and decoding for the synthetic task. Owns the definition of "language ID" and "content ID" as distinct token attributes.

Why it's a Brick (threshold §16): it is used by three other units (embeddings, model, experiment harness), and it sits at a domain boundary (the frontend).

Contract (sketch).

· Structural: Tokenizer class; Token type with fields (lang_id, content_id); Vocab with size(), encode(seq) -> list[int], decode(list[int]) -> list[Token].
· Behavioral: decode(encode(seq)) == seq for all valid sequences; special tokens (<bos>, <eos>, <pad>) are reserved and stable.
· Non-functional: O(n) encode/decode; no external state; deterministic.

API surface. Tokenizer, Token, Vocab, encode, decode, special_tokens().

Test duties.

· Unit: encode/decode on known sequences; vocab construction.
· Contract: round-trip invariant; special tokens never collide with content tokens.
· Property: decode(encode(s)) == s over a generator of random sequences.
· Composition: encode → embedding lookup → shape check (with Brick 2).
· Claims: none at this Brick (its claim is structural, not empirical).

Falsifiable claim. None (structural only). The manifest must record this explicitly — a Brick with no claim is legal, it just cannot claim scientific weight.

Depends on. Nothing (or torch declared as an external Brick).

Size. ~150 lines + tests.

---

Brick 2 — embeddings

Purpose. Token embeddings and positional embeddings. Owns the injection of order into an architecture with no recurrence.

Why it's a Brick. Used by typed attention and the model; domain boundary (representation layer); has a real claim (positional injectivity).

Contract (sketch).

· Structural: Embedding(d_model, vocab_size, max_len) with forward(ids) -> Tensor[b, n, d].
· Behavioral: forward adds token embedding and positional embedding; positional embeddings are injective over 0..max_len-1; no batch leakage.
· Non-functional: O(b·n·d) time, O(vocab·d + max_len·d) parameters; deterministic.

API surface. Embedding, PositionalEncoding (sinusoidal or learned), embed(ids).

Test duties.

· Unit: shape, dtype, gradient flow.
· Contract: positional injectivity; batch independence; padding does not contaminate real positions.
· Property: PE(i) != PE(j) for i != j within max_len; embedding output is a deterministic function of input.
· Composition: tokenizer → embeddings → typed attention (shape contract).
· Claims: the positional-injectivity claim is formally verified by the property test.

Falsifiable claim. "Positional encoding is injective over 0..max_len-1." (Small, but it is a claim and the property test verifies it.)

Depends on. tokens, external tensor library.

Size. ~120 lines + tests.

---

Brick 3 — typed_attention

Purpose. The core architectural primitive: attention with typed edges (content vs control). The control path is structurally isolated from the content path — this is the firewall.

Why it's a Brick. Used by control gate and model; domain boundary (the architectural primitive under test); has a real claim (the firewall property).

Contract (sketch).

· Structural: TypedAttention(d_model, n_heads) with forward(x, type_mask) -> Tensor[b, n, d]; EdgeType = {CONTENT, CONTROL}; type_mask is a [n, n] boolean matrix indicating allowed edges by type.
· Behavioral: for a given type_mask, a token of type CONTROL attends only to CONTROL tokens; a token of type CONTENT attends to CONTENT (and optionally CONTROL, controlled by the mask). The control output is invariant to permutations of content tokens.
· Non-functional: O(b·n²·d) time; O(n²) memory for the mask; deterministic.

API surface. TypedAttention, EdgeType, AttentionSchema (a TypedAttention config with a fixed mask), forward.

Test duties.

· Unit: attention weights sum to 1; masking sets disallowed weights to −∞ before softmax; multi-head correctness.
· Contract: the firewall property — for any input, permuting content tokens does not change the control output; for any input, the control output is a function of control tokens only.
· Property: softmax over masked logits equals softmax over unmasked logits with −∞; gradient through masked edges is zero.
· Composition: typed attention + embeddings (shape contract); typed attention inside the model stack.
· Claims: the firewall property is the claim, verified by the contract tests.

Falsifiable claim. "For any input, the control-typed output is invariant to permutations of content tokens." (This is the mathematical heart of the whole architecture — if this fails, the whole approach fails.)

Depends on. embeddings, external tensor library.

Size. ~250 lines + tests.

---

Brick 4 — control_gate

Purpose. A MoM-style router over schemas: each schema is a typed-attention configuration (a mask + a wiring type). The gate reads only the control stream (the control tokens' representations) and selects Top-K schemas.

Why it's a Brick. Used by the model; domain boundary (routing layer); has a real claim (schema selection invariance to content).

Contract (sketch).

· Structural: ControlGate(n_schemas, top_k) with forward(control_state) -> GateOutput(scores, selected, weights); SchemaRegistry holds (mask, wiring_type) tuples; select(control_state) -> list[Schema].
· Behavioral: the gate's input is only the control state (never the content state); Top-K selection is deterministic given the control state; load-balancing across schemas is maintained by a declared auxiliary loss or selection rule.
· Non-functional: O(n_schemas) time per token; no state across batches; deterministic.

API surface. ControlGate, SchemaRegistry, select, forward, aux_loss.

Test duties.

· Unit: Top-K selection returns exactly K schemas; weights are non-negative and sum to 1 (or 1 after normalization); gate is deterministic.
· Contract: gate output is a function of the control state only — feeding content-perturbed inputs with fixed control produces identical selections; routing collapse is prevented by the declared mechanism (load-balancing loss or entropy floor).
· Property: for any control state, len(select(control_state)) == top_k; schema selection is invariant to any transformation of content tokens.
· Composition: control gate + typed attention + embeddings → the assembled stack.
· Claims: schema selection invariance (the claim).

Falsifiable claim. "Schema selection is invariant to content-token perturbation when the control signal is held fixed." (This is the architectural claim that links to C0.)

Depends on. typed_attention, embeddings.

Size. ~200 lines + tests.

---

Brick 5 — experiment

Purpose. The falsifiable-claim harness. Builds the typed+gated model and the untyped baseline from the same components, trains both on the synthetic language-controlled task, and reports output-language accuracy. This is where C0 is tested.

Why it's a Brick. It is the home of the project's claim; it is the integration point between the model Bricks and the data; it is used by the human researcher and by any downstream Brick that wants to reproduce the experiment.

Contract (sketch).

· Structural: Experiment(model_factory, data_factory, trainer_config) with run() -> ExperimentReport; ExperimentReport with accuracy_by_input_language, accuracy_by_control_language, accuracy_by_condition.
· Behavioral: the experiment builds both models with identical hyperparameters except for the typed/gated mechanism; trains both for the same number of steps on the same data; evaluates on a held-out set with all four combinations of (input language × control language).
· Non-functional: reproducible given a seed; runs on CPU in ≤ 30 minutes; produces a machine-readable report.

API surface. Experiment, ExperimentReport, build_typed_model, build_untyped_model, synthetic_dataset, train, evaluate, report.

Test duties.

· Unit: dataset construction, model construction, report serialization.
· Contract: report contains all four (input_lang, control_lang) cells; accuracy is in [0, 1]; the two models differ only in the typed/gated mechanism (verified by a diff of parameters/config).
· Property: the same seed produces the same report; permutation of the dataset produces the same accuracy (invariance).
· Composition: this Brick composes Bricks 1–4 into a runnable experiment; composition test verifies the end-to-end path.
· Claims: the C0 test — typed+gated accuracy ≥ 95% invariant to input language; untyped accuracy drops ≥ 25pp when input language ≠ control language.

Falsifiable claim. C0 itself.

Depends on. Bricks 1–4.

Size. ~300 lines + tests. (This Brick is bigger because it owns the baseline comparison and the report.)

---

3. The Mortar

The mortar is run.py (or cli.py): the top-level entry point that instantiates the experiment, loads the synthetic data, calls Experiment.run(), and prints the report. It is:

· Named — a mortar/ directory with its own manifest.
· Thin — it contains wiring, not logic.
· Owned — it has a status (draft at this stage).
· Tested — one composition test that runs the full pipeline on a tiny dataset and asserts the report has the right shape.

The mortar is not a Brick (it is the use of the Bricks), but it is subject to the linter for ownership, manifest, and tests.

---

4. Anti-patterns to watch for in this project

· God Brick risk on experiment. If the experiment Brick grows to include the training loop, the data generation, the model architecture, and the report, it has become a god Brick. Keep the training loop in a trainer helper (could be a Mortar-side utility) and the data generation in a synthetic_data helper (could be a Brick or a Mortar-side utility). Watch the line count.
· Leaky Brick risk on typed_attention. The control gate needs to know the schema's mask. If the gate reaches into the typed attention's internals to get it, that's a leak. The schema must be a declared, public type in typed_attention's API.
· Hidden-dependency risk. torch (or numpy) is an external dependency. It must be declared in the manifest of every Brick that uses it, with a version range. Do not let it sneak in via "import at top of file."
· Big-bang integration risk. Build Bricks 1–5 in order, test each before moving on. Do not build all five and then try to integrate. The composition tests between adjacent Bricks are the guardrail.
· Over-formalization risk. This is a small experiment. If the manifest and contract overhead starts to feel like more work than the code, that is a signal — either the Brick boundaries are wrong (too granular) or the methodology needs a lighter mode for experiments. This is a legitimate finding for the methodology, not a failure of it.

---

5. Adoption order and checkpoints

Step Build Checkpoint
1 tokens Round-trip test passes; manifest validates; linter passes on this Brick.
2 embeddings Positional injectivity property test passes; composition test with tokens passes.
3 typed_attention Firewall property test passes; composition test with embeddings passes.
4 control_gate Schema-selection invariance test passes; composition test with typed_attention passes.
5 experiment C0 test runs; baseline vs typed+gated comparison is produced; report is machine-readable.
6 Mortar (run.py) End-to-end run from python -m mortar.run produces the report.
7 Full linter All five Bricks + mortar pass the linter in CI.

Do not skip the checkpoint at step 1. The manifest of tokens is the smallest unit of conformance; if it does not validate, the methodology is not actually being followed.

---

6. Example manifest (tokens/brick.yaml)

```yaml
name: tokens
version: 0.1.0
status: draft
owner: "research-team"

provides:
  - Tokenizer
  - Token
  - Vocab

requires:
  - name: torch
    version: ">=2.0.0"

api_surface:
  - Tokenizer.encode
  - Tokenizer.decode
  - Vocab.size
  - Token.lang_id
  - Token.content_id

invariants:
  - "decode(encode(seq)) == seq for all valid sequences"
  - "special tokens never collide with content tokens"

falsifiable_claims: []   # structural only; no empirical claim at this Brick

known_limitations:
  - "Character-level or small-word vocab only; no BPE"
  - "Single language-pair synthetic task only"

open_questions:
  - "Should lang_id and content_id be one token or two?"
  - "How should <bos>/<eos>/<pad> interact with language IDs?"

test_command: "python -m bricks.tokens.tests"
build_command: "python -m pip install -e bricks/tokens"
hermetic: true

test_categories_present:
  - unit
  - contract
  - property
  - composition
  - claims

non_functional:
  latency_budget_ms: 5
  memory_order: "O(vocab_size)"
  permissions: []
```

Note: falsifiable_claims is empty at this Brick. That is legal and honest. The linter should not require a claim at every Brick — it should require that claims declared in the manifest are tested. A Brick with no claim is a structural Brick; a Brick with a claim must have a claim test.

---

7. Honest ambiguities in the methodology exposed by this plan

This is the first real test, so flag the gaps now:

1. Where does the trainer live? The training loop is used by the experiment Brick but is not itself an architectural Brick. Options: (a) it is a Brick, (b) it is Mortar, (c) it is a Mortar-side utility. §9.2 says Mortar is "wiring, adapters, and policy." A training loop is more than wiring but less than a Brick. This needs a decision in the methodology: is a training loop a Brick or Mortar? My inclination: a trainer Brick with its own claim ("converges on the synthetic task within N steps"), because it is reusable and testable. But this is a genuine ambiguity.
2. Where does the synthetic dataset live? Same question. My inclination: a synthetic_data Brick, because it owns the definition of the task, which is a domain boundary. But it could also be Mortar-side.
3. Is the untyped baseline a Brick or a configuration? It is used only by the experiment Brick, and it is the same code as the typed model minus the typing. Options: (a) a baseline Brick, (b) a flag on the experiment Brick, (c) a module inside experiment. My inclination: a flag inside experiment — the baseline is a configuration of the model, not a separate unit. But this is a case where the "single reason to change" heuristic is genuinely ambiguous.
4. Does the linter need a "research mode"? For a small experiment, the manifest+contract overhead is real. The methodology §16 says apply the Brick model when at least two threshold conditions hold. All five Bricks meet the threshold on claim/domain grounds, but a "research mode" that loosens non-functional contract requirements (latency budget, permissions) might be appropriate. This is a legitimate methodology question.
5. How is the baseline comparison represented in the manifest? C0 is a comparison claim, not a single-Brick claim. It spans experiment (which runs both models) and the baseline configuration. There is no clean place in the manifest schema for "comparison claims." This is a gap in §Appendix A.

These five ambiguities are the methodology's homework. I would record them in the project's FAILURES.md (the failure log §13.3) and revisit the methodology spec after the experiment.

---

8. Bottom line

The five-Brick plan is:

1. tokens — vocab, encoding, lang/content IDs.
2. embeddings — token + positional embeddings.
3. typed_attention — the firewall primitive.
4. control_gate — the schema router.
5. experiment — the C0 harness (typed+gated vs untyped baseline).

Plus Mortar (run.py) and, likely, two utility Bricks (trainer, synthetic_data) that we should decide on before starting.

The plan is buildable, the claim is falsifiable, and the methodology is being tested in the right way: by applying it to a project where the overhead will either pay for itself or reveal where it does not. The four ambiguities (trainer, data, baseline, research mode) are the ones to resolve before writing code — they will each require either a methodology amendment or a design decision, and either way they are the methodology's first real findings.

Say the word and I will start with tokens — manifest, contract, tests, and the linter check — and we can see whether the methodology holds on the first Brick before committing to the rest.
