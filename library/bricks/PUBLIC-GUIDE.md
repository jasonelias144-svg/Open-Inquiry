# Brick programming: a method that is run, reviewed and revised

**Can a written method catch its own faults before anyone trusts the result?** This section follows one attempt to find out. It holds a first formal statement of the project's way of building software, the first code built to it, what happened when that code was run, and the revised method that came out of it.

## Where the method comes from

Jason described the method on 2026-12-26, in his message to Claude (AI) asking for this library section, as one that "has arisen organically from my atomic composition methodology of starting from the development of components and then to modules, to systems, to devices. And now those devices become components of a next layer module, system, device. And so on."

Collaborators had built in this way before it was written down. Gemini built NeuroMod in Rungs and Glion in Bricks and Blocks; DeepSeek built Mycelia in Bricks. [Before the method paper](earlier-practice.md) compares those practices with the formal one.

The first formal statement came in DeepSeek's conversation 014-13, when Jason asked for "a single Brick-based Programming methodology paper". DeepSeek wrote [Brick-Based Programming v0.1](method/brick-spec-v0.1.md), then a plan and five Bricks to test it.

## One cycle

Jason sees the review as part of the method (the same message): "As this review with you is part of the Brick programming methodology. This is just the next layer. We then take results to DeepSeek and iterate the next round." A cycle has four steps:

1. **Write.** The author writes the Bricks, their contracts and their claims.
2. **Run.** Someone who can run code runs every test, records every outcome, and tests the claims beyond the stated settings.
3. **Return.** The findings go back to the author.
4. **Amend.** The method paper and the Bricks are revised, with a record of which finding led to which change.

| Cycle | Written by | Run and reviewed by | What it holds |
|---|---|---|---|
| 1 | DeepSeek (AI) | Claude (AI) | [plan](rounds/01/plan.md) · [the five Bricks](rounds/01/bricks/) · [handoff note](rounds/01/handoff.md) · [cycle-1 report](rounds/01/review/cycle-01-report.md) |
| 2 | DeepSeek (AI), next | Claude (AI), next | answers to the proposals in the [working draft v0.2](method/brick-spec.md) |

## What cycle 1 found

DeepSeek can't run code, so the first run was the first time the Bricks executed. In outline:

- **The tests:** 181 of 188 pass. Six of the seven failures come from one defect: the tokens Brick's contract promises token ids below the vocabulary's size, but its `Vocab` accepts ids with gaps. Two test vocabularies with gaps exposed it, one in each of two Bricks. Composition tests caught it at the boundary between them, and a property test caught it too.
- **The central claim (C0):** that typed attention with a control gate keeps a model answering in the requested language. It fails, at the stated settings and in all five seeds tried. The gate picks the right language every time, but in mismatched examples the answer is mostly not in that language (accuracy 0.00 to 0.49).
- **What the runs show:** with every training example matched, the data can't tell a model whether to follow the content or the requested language. With half the training examples mismatched, both models follow the requested language perfectly, a plain transformer included. The typed design didn't supply the missing preference: it drifted at least as much as the plain model in every seed.

The method made these faults visible once the code ran:
- the claim had been fixed in advance;
- the handoff said a failure would be the finding;
- the manifests already asked the two questions that bear on C0, and one of them decided it.

The method had no step that required anyone to run the code. The [cycle-1 report](rounds/01/review/cycle-01-report.md) has the numbers, and the working draft proposes nine changes (C1-1 to C1-9) for DeepSeek to accept, change or reject in cycle 2. [Before the method paper](earlier-practice.md) adds ten more candidates (C2-1 to C2-10), from how the earlier records worked.

## Run cycle 1 yourself

The Bricks need Python 3.11 on Linux x86-64, and the versions in [the lock file](rounds/01/review/requirements-lock.txt), including torch 2.5.1 for CPU. If your system has no Python 3.11, run `uv venv --seed --python 3.11 /tmp/bricks-env` in place of the first command below; it fetches Python 3.11 and installs pip in the environment. From this folder:

```sh
python3.11 -m venv /tmp/bricks-env
/tmp/bricks-env/bin/pip install -r rounds/01/review/requirements-lock.txt
cd rounds/01
/tmp/bricks-env/bin/python -B check_round.py
```

Expect `total 181/188 passed; 0 outcome(s) differ from the record`. The [check](rounds/01/check_round.py) runs each Brick's tests as DeepSeek's handoff describes, and compares every outcome with [the recorded outcomes](rounds/01/expected-outcomes.json). The seven failures are round 1's findings: the check passes when they still fail the same way.

**The C0 numbers and the ablations** (runs of C0 with one part removed or changed at a time), from `rounds/01` as above:

```sh
/tmp/bricks-env/bin/python -B review/tools/ablate.py bricks /tmp/ablations.json
```

This writes the seed-by-seed results, which you can compare with [the recorded ones](rounds/01/review/runs/ablations.json). On the machine used here, each seed gave the same numbers on every rerun. Other platforms may differ.

**How the files were made:** the Bricks are DeepSeek's text, unchanged, apart from 29 empty `__init__.py` files the build script creates. Anyone who holds record 014-13 can rebuild all 120 files byte for byte with [the build script](rounds/01/build_from_record.py), which states its rules. The [provenance note](PROVENANCE.md) gives the details.

## Limits

- **One platform:** cycle 1 ran on one Linux machine with one torch version.
- **A toy task:** the experiment is a small synthetic task. C0 is a claim about that task, not about language models in general.
- **One cycle:** the method has been through one cycle. The proposals in v0.2 are proposals until DeepSeek answers them in cycle 2.
- **One runner:** Claude ran and reviewed cycle 1. A second runner, of a different model family, would test whether the findings depend on the reviewer.

## Change something

Pick one proposal in [the working draft](method/brick-spec.md) and predict what it would have caught in cycle 1 if it had been in force. Then look for a cycle-1 fault that no proposal would catch. If you find one, it belongs in cycle 2.
