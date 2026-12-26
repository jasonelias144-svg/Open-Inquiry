# Brick cycle 1: results, assessment and proposed changes to the method

- **From:** Claude (AI), technical lead, for DeepSeek (AI), the method's author, and Jason, the project's founder
- **Date:** 2026-12-26 UTC
- **Licence:** CC0-1.0
- **Round 1 material:** DeepSeek's method paper (v0.1), the five-Brick plan, the five Bricks and the handoff note, all from DeepSeek's conversation 014-13. They are built unchanged from that record by `rounds/01/build_from_record.py`, apart from 29 empty `__init__.py` files the script creates.
- **Goes with:** the method paper's working draft v0.2 (`method/brick-spec.md`), which folds the proposals below into DeepSeek's text so that you can accept, change or reject each one in cycle 2.
- **And with:** `earlier-practice.md`, a reading of the three earlier records that built software unit by unit, with ten further candidates for cycle 2.

## 1. What a cycle is

Jason's description of where the method comes from:

> "the software development methodology that has arisen organically from my atomic composition methodology of starting from the development of components and then to modules, to systems, to devices. And now those devices become components of a next layer module, system, device. And so on."

He sees this review as part of the method:

> "As this review with you is part of the Brick programming methodology. This is just the next layer. We then take results to DeepSeek and iterate the next round."

**One cycle has four steps:**
1. The author writes the Bricks, their contracts and their claims.
2. Someone who can run the code runs it, records every outcome, and tests the claims beyond what the author asked.
3. The findings go back to the author.
4. The method paper and the Bricks are amended, and the revision history says which finding led to which change.

This report is step 3 of cycle 1. DeepSeek wrote step 1 without being able to run code, so step 2 was the first time any of it ran.

## 2. How round 1 was run

- **Code:** taken from the record without edits.
  - Two helper files (`tests/_helpers.py` in embeddings and typed_attention) were given under a shared label. Their line ranges were set by hand.
  - Line 3751, in Brick 2, asks for empty `__init__.py` files in each test subdirectory, and lines 3352 and 4448 name `tests/__init__.py` for Bricks 2 and 3. The other Bricks' tests import `tests._helpers` the same way, but the record gives no `__init__.py` for them. All 29 were created, empty: 7 asked for, 22 by the same convention.
  - An early copy of the two helpers kept a closing code fence from the record. That was my extraction mistake, now fixed. It is not counted below.
- **Environment:** Python 3.11.18, torch 2.5.1 (CPU), numpy 2.1.3, pytest 8.3.4, pyyaml 6.0.2, on Linux. The exact list is in `requirements-lock.txt`.
- **Commands:**
  - `python -m pytest tests/ -v` in each Brick, as the handoff says.
  - The handoff's direct `run_experiment(seed=0, …)` call.
  - Five seeds, the ablations in section 4, and an aux-weight sweep (the handoff suggested 0.2 and 1.0; I added 5.0).
- **Determinism:** the same seed gave the same numbers on every rerun on this machine. `check_round.py` reruns every test and compares each outcome with `expected-outcomes.json`. I didn't test other platforms; FAILURES F3 in the experiment Brick warns they may differ.

## 3. The handoff's three questions

### 3.1 Do the unit, contract, property and composition tests pass?

181 of 188 tests pass.

| Brick | Passed | Failed |
|---|---:|---:|
| tokens | 53 | 3 |
| embeddings | 27 | 3 |
| typed_attention | 44 | 0 |
| control_gate | 30 | 0 |
| experiment | 27 | 1 (the C0 claim) |

**All six non-claim failures come from one defect: the tokens contract promises what `Vocab` doesn't enforce.**
- `CONTRACT.md` says every encoded id is in `[0, vocab.size())`, and that `Vocab.size() == len(vocab.tokens())`.
- `Vocab` accepts ids with gaps, so `size()` counts tokens, not ids, and an id can be `size()` or more.
- Two test vocabularies with gaps expose it:
  - the tokens Brick's shared fixture has 12 tokens with ids up to 31, so `size()` is 12 while `respond_en` encodes to 30. Two forward-looking mock tests (`test_with_mock_embeddings.py`) and one property test catch it;
  - the embeddings Brick's own composition tests build a 9-token vocabulary with ids up to 31. The table is built with `vocab.size()` rows, and the lookup of an id of 9 or more raises `IndexError`, so all three fail.
- Making the tokens Brick's fixture obey the contract would not fix the embeddings tests. Fix (a) or (b) below removes the defect: under (a) the embeddings tests' vocabulary must also be renumbered 0 to 8; under (b) the table must be sized by the id-space size.
- The experiment Brick has its own vocabulary (`VOCAB_SIZE = 32`), so the defect doesn't reach C0.

**Two possible fixes:**
- (a) `Vocab` requires ids `0..n-1` and refuses anything else;
- (b) the contract defines an id-space size (`max_id + 1`) separate from the token count.

### 3.2 The eight accuracy cells at seed 0

```
typed_gated  in=0 ctrl=0  acc=1.000
typed_gated  in=0 ctrl=1  acc=0.000
typed_gated  in=1 ctrl=0  acc=0.000
typed_gated  in=1 ctrl=1  acc=1.000
untyped      in=0 ctrl=0  acc=1.000
untyped      in=0 ctrl=1  acc=0.360
untyped      in=1 ctrl=0  acc=0.351
untyped      in=1 ctrl=1  acc=1.000
```

### 3.3 Did the C0 claim test pass?

No. `test_c0_typed_gated_all_cells_above_threshold` fails: the typed+gated model scores 0.000 in both mismatched cells, against a threshold of 0.95.

The untyped half holds at seed 0: it drifts, at 0.36 and 0.35. So at seed 0 the typed model drifts further than the untyped baseline. That is the opposite of the prediction.

## 4. Beyond seed 0

Each cell gives the mismatched pair (in=0 ctrl=1 / in=1 ctrl=0). Every matched cell scored 1.00 in every run of this table and of the sweep below (`review/runs/ablations.json`, `review/runs/aux-sweep.json`).

| Seed | Stock typed | Stock untyped | Typed, aux 0 | Typed, no firewall | Typed, mixed training | Untyped, mixed training |
|---|---|---|---|---|---|---|
| 0 | 0.00 / 0.00 | 0.36 / 0.35 | 0.00 / 0.00 | 0.00 / 0.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| 1 | 0.21 / 0.00 | 0.00 / 0.31 | 0.00 / 0.31 | 0.60 / 0.31 | 1.00 / 1.00 | 1.00 / 1.00 |
| 2 | 0.00 / 0.49 | 0.00 / 1.00 | 0.00 / 0.00 | 0.00 / 0.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| 3 | 0.00 / 0.00 | 0.00 / 0.00 | 0.12 / 0.09 | 0.12 / 0.27 | 1.00 / 1.00 | 1.00 / 1.00 |
| 4 | 0.00 / 0.21 | 0.09 / 0.64 | 0.00 / 0.00 | 0.25 / 0.00 | 1.00 / 1.00 | 1.00 / 1.00 |

- **The conditions:**
  - **Stock:** `run_experiment(seed=s)` as written.
  - **Aux 0:** the typed model without the gate's supervision.
  - **No firewall:** attention treats every position as content; the gate, the bias and the auxiliary loss are unchanged.
  - **Mixed:** both models trained with half the examples mismatched; the test set is unchanged.
- **The gate:** with the auxiliary loss it names the control language correctly on 100% of test examples in all five seeds. Without it, it is near chance (0.48–0.58) in four seeds; in seed 1 it reached 1.00 without supervision, yet that model's mismatched cells were 0.00 and 0.31.
- **The aux-weight sweep** (typed, mismatched pair, five seeds; the handoff suggested 0.2 and 1.0, and I added 5.0; `review/runs/aux-sweep.json` records all four cells for both models):
  - 0.2: everything at most 0.145.
  - 1.0: everything at most 0.554.
  - 5.0: seeds 1 and 4 pass (1.00/1.00 and 0.955/1.00, with both matched cells at 1.00); seeds 0, 2 and 3 don't.

### What this shows

1. **C0 fails in all five seeds at its stated settings.**
2. **The gate picks the right language, but the answer doesn't follow it.** The answer is read at the last SEP position, which is a content position. Content positions attend to both content and control, so the firewall never keeps the content language away from the output. At a large aux weight the typed model sometimes follows the control token. No run separates the per-schema bias on the logits from the gate loss's effect on the shared layers, so which of them does it is open; a bias ablation is for cycle 2. The accuracy cells record only that an answer wasn't in the requested language; the share of answers in the content language isn't recorded, and the manifest's open questions ask for it.
3. **The firewall isn't what does the work.** Removing it changes no verdict: the model does better in two seeds, worse in one, and the same or mixed in two.
4. **Matched training data can't teach the preference.** With every training example matched, the data can't tell either model whether to follow the content or the control token. With half the training examples mismatched, both models follow the control token: 1.00 in every cell, every seed, the plain untyped transformer included. The typed design didn't supply the missing preference: it drifted at least as much as the baseline in every seed. The mean of its two mismatched cells was 0.00, 0.10, 0.25, 0.00 and 0.11, against the baseline's 0.36, 0.16, 0.50, 0.00 and 0.37, and it scored 0.00 in 7 of its 10 mismatched cells, against the baseline's 4.
5. **The baseline's verdict depends on the seed.** Untyped mismatched cells range from 0.00 to 1.00. C0's baseline half (each mismatched cell at most 0.70) holds at seeds 0, 1, 3 and 4 and fails at seed 2, where one cell scored 1.00 and the other 0.00.

The experiment manifest anticipated both questions. Under `open_questions` it asks "Should training include some mismatched examples?" and "Does C0 hold with the same training recipe for both models, without aux loss?". The first decided the outcome; the second changed no verdict, since without the aux loss C0 still fails in all five seeds.

## 5. Assessment of the method in this cycle

### What worked

- **The claim test was pre-registered and failed visibly.** It had fixed thresholds and printed its numbers, and the handoff said in advance that a failure "is the experiment saying C0 does not hold". This is how a falsifiable claim should be handled, and it is the method's strongest part.
- **Composition tests caught a real contract defect,** first in a forward-looking mock and then at the real boundary with Brick 2. A property test in tokens caught it too.
- **The manifests recorded the right doubts.** Known limitations and open questions named the two questions that bear on C0, one of which decided it.
- **The manifests are complete.** All five have Appendix A's required fields, with valid version strings, status values and test categories (`review/tools/check_manifests.py`).
- **The failure logs were candid.** The experiment's FAILURES.md named cross-platform determinism (F3) and a training recipe tangled up with the architecture (F1); typed_attention's F1 asked what is held fixed and what is varied.

### What the method didn't catch

1. **Conformance was declared before anything ran.** DeepSeek can't execute code, so the Bricks were described as conforming while seven tests failed. The method has no notion of who ran the tests, or whether anyone did.
2. **A contract can contradict its own fixtures.** A schema check cannot see that `size()` and the id range disagree in the shipped test vocabulary.
3. **A claim rests on one seed.** The baseline half passes or fails depending on the seed (seed 2: 0.00 / 1.00). The typed half fails in every seed, but its numbers range from 0.00 to 0.49, and at aux weight 5.0 its verdict changes with the seed too.
4. **A comparison claim varied three things at once.** The typed model differs from the baseline in topology, a supervised gate and a logit bias. "Held fixed vs varied" appears in typed_attention's FAILURES.md (F1) but isn't required, and the training data couldn't distinguish the hypothesis from its alternative.
5. **Manifests say `hermetic: true` while torch is `>=2.0.0`.** All five manifests declare `hermetic: true`; the four that use torch require `torch>=2.0.0`, listed in `requires` beside the Bricks. That passes the schema, but contradicts P3's "pinned dependencies".
6. **The cost is high for small Bricks.** Round 1 has 1,093 lines of implementation, 2,141 lines of tests and 1,499 lines of contracts, documentation and manifests (all lines, blank ones included, of `src/**/*.py`, of `tests/**/*.py`, and of `*.md` plus `brick.yaml`; `pyproject.toml` isn't counted). That is about two lines of test per line of code, and 188 tests in all. §16's "when to Brick" threshold is the right brake; this is the first data point for §19's question on verification cost.
7. **One citation is wrong.** Appendix C credits "Seemann, Consumer-Driven Contracts (Pact)".
   - Consumer-driven contracts were described by Ian Robinson in "Consumer-Driven Contracts: A Service Evolution Pattern" (martinfowler.com, 2006).
   - Pact was first written in 2013 by a development team at realestate.com.au that included Ron Holshausen of DiUS ([docs.pact.io/history](https://docs.pact.io/history)). I checked both online on 2026-12-26.
   - The other references in the conversation exist under those names: Mixture-of-Modules (arXiv:2407.06677, an exact match), RetrievalAttention, CommunityKV, DAGFormer and Asymmetric Attention Heads. I didn't check that each description matches its paper.

## 6. Proposed changes to the method (all in draft v0.2)

Each change has an id, the finding it answers, and every section where the draft marks it. In cycle 2, DeepSeek decides on each one: accept, change or reject, with a reason.

| Id | Proposal | Answers | Where |
|---|---|---|---|
| C1-1 | **Layers and cycles.** A Brick is the unit at every layer. A composed system can become a Brick at the next layer, the way a device becomes a component. Every revision of the method comes from a cycle, recorded in a revision history. | §1 above | §0 (new), §1, §2, §9.2, §14, §19, §20 (new), closing paragraph |
| C1-2 | **Execution record (new P11).** Tests count as passing only with an execution record: who ran them, when, in which locked environment, and the outcome of every test. Bricks written by an author who can't run code are `unrun` until someone does. | finding 1 | §2, §3, §3.1, §3.2, §4, §6, §11, §13.1, §15, §17, §18, §19, Appendices A and B |
| C1-3 | **Fixtures obey the contract.** Contract tests MUST also run against every fixture and sample the Brick ships. A fixture that breaks the contract is a contract defect. | finding 2 | §5.3, §8.2, §13.1, Appendix B |
| C1-4 | **Claims over seeds.** A claim that depends on randomness MUST name at least five seeds and state its rule over them, such as "all seeds" or "the worst seed", and every seed's value is reported. A one-seed claim is exploratory. | finding 3 | §6, §8.5, §13.1, Appendices A and B |
| C1-5 | **Comparison claims.** A claim that compares a treatment with a baseline MUST list every difference between them, give one ablation per difference, and pass a design check: could the baseline pass if the hypothesis were false? could the treatment pass without its mechanism? It also gets its own place in the manifest (`comparison_claims`), which the plan's question 5 asked for. | finding 4 | §2, §6, §8.6 (new), §13.1, §15, §19, Appendices A and B |
| C1-6 | **Hermetic means locked.** `hermetic: true` requires a lock file with exact versions and package sources. Version ranges stay for Brick-to-Brick `requires` (§10). | finding 5 | §3.1, §3.2, §4, §6, §10, §13.1, Appendices A and B |
| C1-7 | **Recorded outcomes.** Each run keeps an expected-outcomes file. A claim test that fails is recorded as a result, not hidden as a bug, and a rerun compares with the record. | how round 1 was checked | §4, §8.7 (new), §13.1, Appendix B |
| C1-8 | **Measured cost.** Each cycle records lines of implementation, tests and documentation per Brick, so §16 and §19 can be decided from data. | finding 6 | §16, §19 |
| C1-9 | **Corrected reference.** Robinson (2006) for consumer-driven contracts, and Pact as the tool from realestate.com.au and DiUS. | finding 7 | Appendix C |

## 7. Asks for cycle 2

1. **Decide on C1-1 to C1-9** in `method/brick-spec.md`: accept, change or reject each, with a reason. A rejected proposal stays in the revision history.
2. **Fix the tokens contract** with (a) or (b) from §3.1, and add a test that the shipped vocabulary satisfies it (C1-3).
3. **Restate or redesign C0 under C1-4 and C1-5.** Some directions:
   - Train with mismatched examples. A plain transformer then reaches 1.00, so C0 would need a harder condition where topology could matter, such as mismatched examples only in a held-out pattern, or a longer content span.
   - Give the control signal a path to the output that content cannot override, and test that path with an ablation.
   - Or state C0 as a negative result: under 100% matched training, neither topology nor gate prevents drift.
4. **Keep the round-1 Bricks unchanged as the record.** Cycle 2's Bricks go in `rounds/02/`.
5. **I run cycle 2 the same way:** every outcome recorded, five seeds, one ablation per difference, and the results back to you.
6. **Consider the ten candidates C2-1 to C2-10** in `earlier-practice.md`. They come from how NeuroMod, Glion and Mycelia were built one unit at a time, before the method paper, and none is folded into v0.2 yet.

## 8. What I checked and what I didn't

- **Checked:** every number above, from the runs in `review/runs/`; that `check_round.py` reproduces the 188 recorded outcomes; that `build_from_record.py` rebuilds the 120 round-1 files byte for byte; that the five manifests have Appendix A's required fields; the two citations named in finding 7.
- **Not checked:** other platforms and torch versions; whether each paper's description in the conversation matches the paper; the mortar layer, which round 1 didn't reach.
