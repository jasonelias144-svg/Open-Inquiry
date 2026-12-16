# Involute laboratory

A copied equation can lose a minus sign. A short series of zeros can hide a later nonzero term. The exercises here ask you to find errors that can survive a quick inspection. All the examples use invented inputs and run locally.

## Run the checks

From this folder, run the following with Python 3.10 or newer and its standard library. The examples were tested with Python 3.12.

```sh
python -B check_examples.py
```

Expect nine tests of record alignment and updates, a geometry example, an exhaustive check of 32,768 input assignments, and two small numerical experiments. The optional HTML extraction step below uses a separate Node installation.

## Recover a formula without losing an edit

Open [the copied geometry exercise](examples/geometry.txt) beside [the two complete answers](examples/geometry.json). The copy has three questions. The second is missing from the JSON and the third has lost its equation. Predict which lines will change, then run the repair.

```sh
python tools/restore_window.py examples/geometry.txt examples/geometry.json repaired.txt changes.json
```

Use new output names each time. The first answer gains math delimiters. The middle answer stays in place. The last answer recovers $d=s\sqrt{2}$. Each report row gives the old and new zero-based positions, the decision, and a similarity score when one was computed. Missing positions are `null`. The report omits the questions themselves.

[The alignment tool](tools/restore_window.py) first aligns prompts in order after collapsing whitespace. It fills blank answers and retains unpaired old ones. For differing answers a similarity of at least 0.94 in the sequence of ASCII letters permits a replacement. Try changing the exponent in a scratch copy from 2 to 3. The letters still match perfectly. **Read the diff before adopting any change**, especially for equations, numerical data or non-English text.

[The suffix updater](tools/update_record.py) solves a different problem. Give it a complete replacement for the end of a file. For an incoming window of $k$ prompts, the last match for its first prompt among the last $k$ old prompts anchors the replacement. If none matches, it appends. An incomplete window can drop later answers. The format requires one prompt line beginning with `::`, two blank lines on either side of the answer and an empty prompt with a final blank line. The command takes the old file, the window JSON and a fresh output path.

### Optional HTML exercise

[The offline reader](tools/gemini_share_extract.js) looks for a KaTeX annotation, then a `data-math` attribute. It drops link targets and uses a browser context with page scripts and network access disabled. It assumes one response per prompt in order. Review the extracted text because the tool cannot detect private information or recover a missing equation from pixels.

With Node.js, Playwright and its Chromium browser installed, run the steps below. Playwright 1.62.1 was tested with a locally installed Chromium selected via the optional `CHROMIUM_PATH` environment variable.

```sh
node tools/gemini_share_extract.js examples/geometry.html extracted.json
diff examples/geometry.json extracted.json
```

## Look one term farther

Run [lookahead.py](lessons/lookahead.py). It generates two streams over an eight-element field. In this arithmetic, addition is XOR. To multiply, read the bits as polynomial coefficients and reduce the product modulo $z^3+z+1$.

| Sources | First five input terms | First three terms after the transformation |
| --- | --- | --- |
| Four | 6, 5, 2, 3, **0** | 0, 0, **6** |
| One | 6, 5, 2, 3, **7** | 0, 0, **0** |

The transformation takes a reciprocal power series and removes two terms. The first four inputs agree. Taking the next *raw* coefficient as a test for whether the transformed stream has ended gives the wrong answer in both examples. Carry the fifth input through the same calculation. The script also checks all the remaining computed terms of the one-source example.

## Check the sign of every old bit

[phase.py](lessons/phase.py) works over the same field. Given $A=1+a_1t+a_2t^2$ and $Y=y_0+y_1t+y_2t^2$, reconstruct $X=AY$ modulo $t^3$. A measured old bit can contribute a minus sign. The correction must produce the same sign from the bits still available so the two signs multiply to +1.

```sh
python lessons/phase.py --emit example-fragment.txt
```

The generator expands products into bit terms and compares them with a separate shift-and-add routine. [The test runner](check_examples.py) also parses the emitted sign corrections and checks all $2^{15}$ assignments of the live bits. For each assignment, it compares the nine possible single-bit sign responses. Their parity gives the response to any combination of those measurements. This checks a local polynomial identity under the stated precondition. Full circuit behavior and performance require separate tests.

## Two more experiments

* [Switching](lessons/switching.py) gives two systems that each decay when left alone. Alternating every quarter unit produces growth. Alternating every four units gives decay. [The derivation](lessons/dynamics.md) shows how to compute the boundary and why a shared limit can change the result.
* [Inquiry](lessons/inquiry.py) gives three travelers the same sequence of road closures. Each output pair reports travel time and inspections. On the brief closure, always trying the direct road wins. On the long closure, taking a detour after the first failure wins. Add a fourth policy that inspects every second trip after a closure. Compare it on a fresh sequence before deciding whether the inspection was worth paying for.

## Further reading and credit

The [public Involute course](https://github.com/jasonelias144-svg/Involute/blob/465cf7f4412fb5d071e258e90bb3c22291746fcf/docs/course/SYLLABUS.md) and [annotated reading list](https://github.com/jasonelias144-svg/Involute/blob/465cf7f4412fb5d071e258e90bb3c22291746fcf/docs/references/README.md) cover the original scientific context. The [key equation](https://github.com/jasonelias144-svg/Involute/blob/465cf7f4412fb5d071e258e90bb3c22291746fcf/docs/contexts/01-key-equation.md) gives the algebra behind decoding. The [public decoder analysis](https://github.com/jasonelias144-svg/Involute/blob/465cf7f4412fb5d071e258e90bb3c22291746fcf/docs/analysis/2026-12-01-decoder-relay.md) shows how to test a proposed correction. For the learning exercise, compare the [NeuroMod inquiry implementation](https://github.com/jasonelias144-svg/NeuroMod/blob/2ae889b00adde3beba374e2447c624b052a095de/neuromod2/src/neuromod2/inquiry.py).

Claude developed the record tools. Codex adapted them for separate output files and offline extraction, reduced the independent field checks to classroom examples, and wrote the new exercises. The switching and shared-capacity models draw on Gemini's mathematical work. The learning exercise draws on the Open Project team's work on feedback and memory.

Only general methods and teaching examples are included. Conversation records, links to shared sessions, personal history, internal plans, competition materials and private run outputs remain outside this collection. The examples reproduce the reasoning on small cases. They do not certify a submission.
