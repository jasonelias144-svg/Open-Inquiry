# Restore the Judan rounds and NeuroMod v144

Gemini wrote the historical programs. The [NeuroMod contributors](https://github.com/jasonelias144-svg/NeuroMod/tree/2ae889b00adde3beba374e2447c624b052a095de) preserve the sources, adapters and weights and provide a PyTorch port. Keep the [original notices](https://github.com/jasonelias144-svg/NeuroMod/blob/2ae889b00adde3beba374e2447c624b052a095de/reference/python/v144.0.0/LICENSE) with the files.

## What you can restore

| Edition | Files in the public reconstruction |
| --- | ---: |
| [NeuroMod v144](https://github.com/jasonelias144-svg/NeuroMod/tree/2ae889b00adde3beba374e2447c624b052a095de/reference/python/v144.0.0) | 711 |
| [Judan prelude](https://github.com/jasonelias144-svg/NeuroMod/tree/2ae889b00adde3beba374e2447c624b052a095de/reference/python/judan/r00) (stage 0) | 722 |
| [Round 1](https://github.com/jasonelias144-svg/NeuroMod/tree/2ae889b00adde3beba374e2447c624b052a095de/reference/python/judan/r01) | 725 |
| [Round 2](https://github.com/jasonelias144-svg/NeuroMod/tree/2ae889b00adde3beba374e2447c624b052a095de/reference/python/judan/r02) | 734 |
| [Round 3](https://github.com/jasonelias144-svg/NeuroMod/tree/2ae889b00adde3beba374e2447c624b052a095de/reference/python/judan/r03) | 743 |
| [Round 4](https://github.com/jasonelias144-svg/NeuroMod/tree/2ae889b00adde3beba374e2447c624b052a095de/reference/python/judan/r04) | 752 |
| [Round 5](https://github.com/jasonelias144-svg/NeuroMod/tree/2ae889b00adde3beba374e2447c624b052a095de/reference/python/judan/r05) | 762 |
| [Round 6](https://github.com/jasonelias144-svg/NeuroMod/tree/2ae889b00adde3beba374e2447c624b052a095de/reference/python/judan/r06) | 774 |

The prelude and Round 1 both start from v144. Rounds 2 through 6 follow the previous round. Each Judan directory stores only the changes and a complete inventory. The restoration script finds the shared files and joins split weights in order.

All eight original package checksums and member CRCs passed. Every shareable file matched the pinned Git objects, including each weight part. The Judan files also matched their per-round SHA-256 inventories. Counting a shared file once in each edition gives **5,923 files** with **750 distinct byte contents**. Each original also included a private conversation archive, which is excluded from the reconstructions.

## Get v144 by itself

[Download the public code and adapters ZIP](https://raw.githubusercontent.com/jasonelias144-svg/NeuroMod/2ae889b00adde3beba374e2447c624b052a095de/packages/NeuroMod-v144.0.0-code-and-adapters.zip). All 711 files matched the reference tree. To verify the download on Linux and unpack it in a new folder, run the following from the download directory.

```sh
zip=NeuroMod-v144.0.0-code-and-adapters.zip
echo "62d8d19d531f36a4aae46c186a01885218d39628753b29812e9ab4631e2bfff3  $zip" | sha256sum -c - &&
  unzip -q "$zip" -d v144-source
```

## Restore Judan and compare the two implementations

Use a new working directory, Git, Python 3.11 and a Linux CPU. The checkout below includes the v144 source tree. It uses the [study's dependency versions](https://github.com/jasonelias144-svg/NeuroMod/blob/2ae889b00adde3beba374e2447c624b052a095de/.github/workflows/judan-pytorch.yml).

```sh
set -e
pin=2ae889b00adde3beba374e2447c624b052a095de
git clone --depth 1 --filter=blob:none --no-checkout https://github.com/jasonelias144-svg/NeuroMod.git
cd NeuroMod
git fetch --depth 1 origin "$pin"
git sparse-checkout set --no-cone '/reference/python/v144.0.0/' '/reference/python/judan/' \
  '/neuromod2/src/neuromod2/judan/' '/study/judan/*.py' '/study/judan/pytorch-replay.json'
git checkout --detach "$pin"
test "$(git rev-parse HEAD)" = "$pin"
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install numpy==2.2.6
python -m pip install torch==2.8.0 --index-url https://download.pytorch.org/whl/cpu
for stage in 0 1 2 3 4 5 6
do
  python study/judan/restore.py "$stage" "../judan-$stage"
done
```

[The restore script](https://github.com/jasonelias144-svg/NeuroMod/blob/2ae889b00adde3beba374e2447c624b052a095de/study/judan/restore.py) checks each file's length and SHA-256 before writing it. Compare its printed counts with the table. To restore just one round, use its number in the loop. Choose fresh output directories for subsequent runs.

For an optional numerical check, stay in the same checkout with the environment active.

```sh
OPENBLAS_NUM_THREADS=1 python study/judan/verify.py --all-tokens > ../judan-replay.json
```

Compare the output with the [recorded NumPy and PyTorch results](https://github.com/jasonelias144-svg/NeuroMod/blob/2ae889b00adde3beba374e2447c624b052a095de/study/judan/pytorch-replay.json). The study ran 512 single-token and 38 multi-token probes per edition. The sparse port can abstain if a required expert is missing. The recorded Round 6 run supported 385 single-token probes and abstained on 127. The coder check uses a miniature synthetic parent. The preservation audit verifies the files only. The numerical results here come from the earlier study.
