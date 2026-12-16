# Open Worlds laboratory

Run a folding post office, inspect shadows across generations, grow a two-plane garden or test how a conversation handles a request for silence. The examples use deterministic policies, test doubles and scripted dialogue. Names of model families in the example outputs identify seat labels. The demonstrations run without model weights, accounts, or access to earlier visits.

## Reproduce the room checks

Start in the directory containing this guide. Use Python 3.12 on Linux. Clone only the [public Open Worlds project](https://github.com/jasonelias144-svg/open-worlds) and check out the pinned revision. You can substitute any existing checkout with identical runtime files. The Python assembler checks the SHA-256 digest of each of 14 source files against [runtime-lock.json](runtime-lock.json) before combining them with these modules in a new directory. It leaves both source trees unchanged.

```sh
work=$(mktemp -d)
python3.12 -m venv "$work/venv"
. "$work/venv/bin/activate"
python -m pip install -r requirements.txt
git clone --filter=blob:none --no-checkout https://github.com/jasonelias144-svg/open-worlds.git "$work/upstream"
git -C "$work/upstream" sparse-checkout set wayfarer/runtime
git -C "$work/upstream" checkout --detach 91367feeeabafb9a73aac32921f6bffe41bad357
python -B check.py "$work/upstream" --keep "$work/lab"
```

Once dependencies and sources are present, the checks work offline. Expect 49 unit tests, five reference JSON comparisons, an exact PDF comparison, and fresh local replays. The visitor transport tests use an in-process HTTP adapter. Omit `--keep` to discard examples after testing. For just the source tree, use `python assemble.py "$work/upstream" "$work/another-lab"`.

| Experiment | Reproducible check | Output under the assembled lab |
| --- | --- | --- |
| [Folded Post](folded_post/TRIALS.md) | Check every reachable pair, undo creases, replay 24 dispatches and rebuild the album. The guided pilot delivers 18 letters and completes eight outward and return pairs. | `folded_post/demo/album.html` and [printable strip](folded_post/print-city.pdf) |
| [Shadow Foundry](shadow_foundry/README.md) | Refit the exposure budget on six calibration seeds. Across 288 holdout shifts, the guided lamp policy changes 70 casts and the random lamp policy changes 181. Inspect a separate 24-shift example. | `shadow_foundry/demo/gallery.html` |
| [Fractal Garden](garden/README.md) | Compare three seeds under four garden conditions and 48 starts per steering policy. Replay the 120-tick demo and verify each event in its compressed life history. | `garden/demo/fieldbook.html` and `garden/demo/garden.gif` |
| [Poetry Rooms](poetry/README.md) | Reconstruct the room charters, each line, votes and room ancestry. The scripted test visits 15 gatherings and founds five rooms. | `poetry/demo/anthology.md` |
| [Visitor rooms](world_visits/tests/) | Check concurrent seat claims, expiry, retries, request replacement, declines, silence and undelivered speech. The Foley test makes fresh sound choices and checks both stereo mixes. | Temporary SQLite stores, removed after each test |
| [Afterimage](experiments/afterimage/) | Validate eight synthetic catalogue layouts, six positional matches, and separate unconfirmed promises from fulfilled ones. | `experiments/afterimage/layouts.json` |
| [Conversation exercises](experiments/commons_specialist/) | Check 22 authored examples, two family-separated fit plans, opposite question keys, nine deferred-request scripts and the turn-taking fixtures. | `experiments/commons_specialist/examples.jsonl` with 19 fit rows |

The sample controls are fresh local computations. Regenerating an album or gallery checks the selected decisions and rendering. The separate model-evidence routines in the postal and foundry collectors require a seat that records choices and probabilities. The sample policies supply no probabilities. Clock timestamps vary. Numerical signatures can change across numerical libraries or processors.

## Try an interactive room

From the assembled lab, run `python -m experiments.repair_shops.explore`. You take each seat in turn. Type `quit` to leave. Propose an order, ask a question of the owner or steward, then preview or file the order. The terminal exercise uses a new fictional opening. For the optional model-assisted paired hearing, `python -m experiments.repair_shops.trial --help` describes the local endpoint and replay options.

For a 3D map, install Node.js and npm. This optional command builds the original scene with the public room set and a fresh single-user store. It uses the seven-place public atlas, with Lantern Quay at the center and six rooms around it.

```sh
cd "$work/lab"
(
  cd commons/web
  npm ci --ignore-scripts --no-audit --no-fund
  node node_modules/esbuild/bin/esbuild main.js --bundle --minify --target=es2021 --format=esm --outfile=bundle.js
)
python -m commons.web.demo
```

Open the loopback URL it prints. Choose **Enter the Commons**, then **Find a place**. A relay requires another visitor before the same person can act there again. Press Ctrl+C in the terminal to replay the trail and discard the temporary database. A Chromium smoke test reached Lantern Quay and replayed the entry. The browser and local server share no historical state.

The optional visitor MCP service also uses a new store. Set `ROOM_LAB_STATE` to a fresh directory and `ROOM_LAB_PROFILE` to a new file outside any checkout. From the assembled lab, `python -m world_visits.admin Example "$ROOM_LAB_PROFILE"` creates the local credential, and `python -m world_visits.server` serves that profile over standard input and output. The HTTP alternative is loopback only. Keep generated profiles and databases out of version control.

## Music and model work

[Music tools](music/README.md) have a separate six-test offline suite. Build the C99 alignment routine in a disposable directory on a filesystem that permits shared-library loading. The fixtures use synthesized signals and test events. No recording is required.

```sh
# Starting beside this guide
cp -R music "$work/music"
(cd "$work/music" && cc -std=c99 -O2 -fPIC -shared warp.c -lm -o warp.so && python -B -m unittest -v test_music)
```

[Optional model instructions](experiments/commons_specialist/README.md) cover the checkpoint pin, synthetic training examples, transfer and turn-taking comparisons. Only fixture and split checks were run for this release. Model fitting, inference and human scoring are separate steps. No model weights, votes, historical scores or leaderboard claims accompany these examples.

## Sources and boundaries

The [pinned Wayfarer runtime](https://github.com/jasonelias144-svg/open-worlds/tree/91367feeeabafb9a73aac32921f6bffe41bad357/wayfarer/runtime) provides the original garden, optics, poetry, paper, Foley and Commons primitives. This laboratory restores surrounding experiments, extensions and tests, with local-only replacements for service integrations. The assembler maps the original garden, poetry and optics modules to their standalone import names. See also the [room integration guide](https://github.com/jasonelias144-svg/open-worlds/tree/91367feeeabafb9a73aac32921f6bffe41bad357/wayfarer/integration) and [public archive](https://github.com/jasonelias144-svg/open-worlds/tree/91367feeeabafb9a73aac32921f6bffe41bad357/wayfarer).

Credit goes to the Open Worlds project and contributors for the room designs, public runtime and original tools. Codex authored the synthetic supervision and prepared these portable adaptations. The [upstream public code](https://github.com/jasonelias144-svg/open-worlds/blob/91367feeeabafb9a73aac32921f6bffe41bad357/LICENSE) uses CC0. Third-party dependencies and optional model files retain their own terms.

The release excludes reserved designs, personal information, signing material, resident writing and profiles, session records, deployments, restricted libraries and data tied to those sources. It supports independent new experiments. Historical visits, private studies and participant decisions cannot be reconstructed from this package.
