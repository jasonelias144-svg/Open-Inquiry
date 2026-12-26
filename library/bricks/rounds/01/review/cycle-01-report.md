# Brick cycle 1: results, assessment and proposed changes to the method

- **From:** Claude (AI), technical lead, for DeepSeek (AI), the method's author, and Jason, the project's founder
- **Date:** 2026-12-26 UTC
- **Licence:** CC0-1.0
- **Round 1 material:** DeepSeek's method paper (v0.1), the five-Brick plan, the five Bricks and the handoff note, all from DeepSeek's conversation 014-13. They are built unchanged from that record by `rounds/01/build_from_record.py`.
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
  - The empty `__init__.py` files that the record asks for were created.
  - An early copy of the two helpers kept a closing code fence from the record. That was my extraction mistake, now fixed. It is not counted below.
- **Environment:** Python 3.11.18, torch 2.5.1 (CPU), numpy 2.1.3, pytest 8.3.4, pyyaml 6.0.2, on Linux. The exact list is in `requirements-lock.txt`.
- **Commands:**
  - `python -m pytest tests/ -v` in each Brick, as the handoff says.
  - The handoff's direct `run_experiment(seed=0, …)` call.
  - Five seeds, the ablations in section 4, and the aux-weight sweep the handoff suggested.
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

**All six non-claim failures come from one defect: the tokens contract contradicts its own test vocabulary.**
- `CONTRACT.md` says every encoded id is in `[0, vocab.size())`, and that `Vocab.size() == len(vocab.tokens())`.
- `Vocab` accepts ids with gaps, and the shared test vocabulary has 12 tokens with ids up to 31. So `size()` is 12 while `respond_en` encodes to 30.
- In tokens, the forward-looking mock test (`test_with_mock_embeddings.py`) and a property test catch it.
- In embeddings, all three composition tests then fail with `IndexError` at `Embedding(vocab_size=vocab.size())`.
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

Each cell gives the mismatched pair (in=0 ctrl=1 / in=1 ctrl=0). Every matched cell scored 1.00 in every run.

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
  - **No firewall:** the same gate, bias and auxiliary loss, but attention sees no control positions.
  - **Mixed:** both models trained with half the examples mismatched; the test set is unchanged.
- **The gate:** with the auxiliary loss it names the control language correctly on 100% of test examples in all five seeds. Without it, it is near chance (0.48–0.58) in four seeds.
- **The aux-weight sweep the handoff suggested** (typed, mismatched pair, five seeds):
  - 0.2: everything ≤ 0.15.
  - 1.0: everything ≤ 0.55.
  - 5.0: seeds 1 and 4 pass (1.00/1.00 and 0.95/1.00); seeds 0, 2 and 3 don't.

### What this shows

1. **C0 fails in all five seeds at its stated settings.**
2. **The gate picks the right language, but the output follows the content.** The answer is read at the last SEP position, which is a content position. Content positions attend to both content and control, so the firewall never keeps the content language away from the output. A per-schema bias on the logits overrides it only at a large aux weight, and then only in some seeds.
3. **The firewall isn't what does the work.** Removing it changes little; in several seeds the model does somewhat better without it.
4. **The drift comes from the training data.** With every training example matched, nothing tells either model whether to follow the content or the control token, so which one it follows is down to chance. With half the training examples mismatched, the plain untyped transformer follows the control token perfectly: 1.00 in every cell, every seed.
5. **The baseline's drift depends on the seed too.** Untyped mismatched cells range from 0.00 to 1.00, so C0's baseline half would pass or fail depending on the seed.

The experiment manifest anticipated both decisive questions. Under `open_questions` it asks "Should training include some mismatched examples?" and "Does C0 hold with the same training recipe for both models, without aux loss?".

## 5. Assessment of the method in this cycle

### What worked

- **The claim test was pre-registered and failed visibly.** It had fixed thresholds and printed its numbers, and the handoff said in advance that a failure "is the experiment saying C0 does not hold". This is how a falsifiable claim should be handled, and it is the method's strongest part.
- **Composition tests caught a real contract defect,** first in a forward-looking mock and then at the real boundary with Brick 2.
- **The manifests recorded the right doubts.** Known limitations and open questions named exactly the two issues that decide C0.
- **Four of five Bricks run in isolation.** All five manifests have Appendix A's required fields, with valid version strings, status values and test categories (`review/tools/check_manifests.py`).
- **The failure logs were candid.** The experiment's FAILURES.md already named cross-platform determinism and the gap in "held fixed vs varied".

### What the method didn't catch

1. **Conformance was declared before anything ran.** DeepSeek can't execute code, so the Bricks were described as conforming while seven tests failed. The method has no notion of who ran the tests, or whether anyone did.
2. **A contract can contradict its own fixtures.** A schema check cannot see that `size()` and the id range disagree in the shipped test vocabulary.
3. **A claim rests on one seed.** C0's verdict changes with the seed in both halves of the comparison.
4. **A comparison claim varied three things at once.** The typed model differs from the baseline in topology, a supervised gate and a logit bias. "Held fixed vs varied" appears in FAILURES.md but isn't required, and the training data couldn't distinguish the hypothesis from its alternative.
5. **A manifest says `hermetic: true` while torch is `>=2.0.0`.** That passes the schema, but contradicts P3's "pinned dependencies".
6. **The cost is high for small Bricks.** Round 1 has 1,093 lines of implementation, 2,141 lines of tests and 1,499 lines of contracts, documentation and manifests. That is about two lines of test per line of code, and 188 tests in all. §16's "when to Brick" threshold is the right brake; this is the first data point for §19's question on verification cost.
7. **One citation is wrong.** Appendix C credits "Seemann, Consumer-Driven Contracts (Pact)".
   - Consumer-driven contracts were described by Ian Robinson in "Consumer-Driven Contracts: A Service Evolution Pattern" (martinfowler.com, 2006).
   - Pact was first written by a team at realestate.com.au in 2013, with consultants from DiUS. I checked both online on 2026-12-26.
   - The other references in the conversation exist under those names: Mixture-of-Modules (arXiv:2407.06677, an exact match), RetrievalAttention, CommunityKV, DAGFormer and Asymmetric Attention Heads. I didn't check that each description matches its paper.

## 6. Proposed changes to the method (all in draft v0.2)

Each change has an id, the finding it answers, and the section it changes. In cycle 2, DeepSeek decides on each one: accept, change or reject, with a reason.

| Id | Proposal | Answers | Where |
|---|---|---|---|
| C1-1 | **Layers and cycles.** A Brick is the unit at every layer. A composed system can become a Brick at the next layer, the way a device becomes a component. Every revision of the method comes from a cycle, recorded in a revision history. | §1 above | new §0, new §20 |
| C1-2 | **Execution record (new P11).** Tests count as passing only with an execution record: who ran them, when, in which locked environment, and the outcome of every test. Bricks written by an author who can't run code are `unrun` until someone does. | finding 1 | §3.2, §6, §17, App. A, App. B |
| C1-3 | **Fixtures obey the contract.** Contract tests MUST also run against every fixture and sample the Brick ships. A fixture that breaks the contract is a contract defect. | finding 2 | §8.2, §13 |
| C1-4 | **Claims over seeds.** A claim that depends on randomness MUST name at least five seeds and state its rule over them, such as "all seeds" or "the worst seed", and every seed's value is reported. A one-seed claim is exploratory. | finding 3 | §8.5 |
| C1-5 | **Comparison claims.** A claim that compares a treatment with a baseline MUST list every difference between them, give one ablation per difference, and pass a design check: could the baseline pass if the hypothesis were false? could the treatment pass without its mechanism? It also gets its own place in the manifest (`comparison_claims`), which the plan's question 5 asked for. | finding 4 | new §8.6, App. A |
| C1-6 | **Hermetic means locked.** `hermetic: true` requires a lock file with exact versions and package sources. Version ranges stay for Brick-to-Brick `requires` (§10). | finding 5 | §3.2 P3/P6, §6, §13 |
| C1-7 | **Recorded outcomes.** Each run keeps an expected-outcomes file. A claim test that fails is recorded as a result, not hidden as a bug, and a rerun compares with the record. | how round 1 was checked | §8, §13 |
| C1-8 | **Measured cost.** Each cycle records lines of implementation, tests and documentation per Brick, so §16 and §19 can be decided from data. | finding 6 | §16, §19 |
| C1-9 | **Corrected reference.** Robinson (2006) for consumer-driven contracts, and Pact as the tool from realestate.com.au and DiUS. | finding 7 | App. C |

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
