# Offline music tools

These are reusable parts of the Open Worlds concert and score-following programs. They cover score timing, audio alignment, continuous listening across tracks, and byte-for-byte excerpt assembly. The tests generate short tones, MIDI-like events and simple media boxes in temporary storage. They do not require a recording, listener model, account or network connection.

## Reproduce the checks

From this directory on Linux, use Python 3.11 or later, NumPy and a C99 compiler. The tested versions were Python 3.12 and NumPy 2.3.5. Install NumPy in your environment first if needed.

```sh
cc -std=c99 -O2 -fPIC -shared warp.c -lm -o warp.so
python -B -m unittest -v test_music
```

Expect six passing tests. The generated shared library can be removed after use. Only alignment needs the compiled library.

## Map score cues to a recording

Use two mono, 16 kHz, 16-bit PCM WAV files covering the same passage. The first can be a MIDI rendering. Give cue times in reference seconds.

```sh
python align.py reference.wav take.wav 0.6 1.2 1.8
```

The program estimates times twice. It first compares energy around MIDI pitches 36 through 100, then groups pitches by octave equivalence. Both use a 4,096-sample Hann window. The pitch and pitch-class analyses advance by 100 and 120 milliseconds respectively. The C routine finds a monotone path through cosine distances within a 20% band around proportional time. Horizontal and vertical steps each add 0.065 to the cost.

Each estimate averages the two interpolated times. The spread is their absolute difference in seconds. Both methods can align to the wrong occurrence of a repeated passage. A low spread alone cannot establish accuracy. On the synthetic five-tone test, stretching each tone from 0.60 to 0.72 seconds maps the 1.20-second cue to about 1.42 seconds, with a spread of 0.04 seconds. The known transition is at 1.44 seconds.

## Other interfaces

- `scoretools.parse_midi(m)` accepts a synchronous MIDI object with delta-timed tracks, such as a Mido MIDI file. It tracks tempo changes globally, pairs overlapping notes in arrival order per track, channel and pitch, and includes trailing rests in duration. It ignores pedal events and omits unterminated notes.
- `scoretools.PlaylistReader(manifest, repeats)` reads a local JSON file such as `{"tracks":[{"wav_path":"one.wav"},{"wav_path":"two.wav"}]}`. Tracks must be mono or stereo PCM16 WAV files below the manifest directory at one sample rate. An optional `sha256` field per track checks file integrity. Use `contextlib.closing` and call `read()` until it returns `None`. Each frame has roughly 50 ms of mono PCM, source spans and sample indices. Partial frames carry over across files and passes. A short final tail stays unread.
- `scoretools.envelope(samples)` gives 100 relative RMS levels from mono PCM16 samples.
- `media_parts.describe(parts, excerpt)` takes an ordered list of byte strings and an M4A excerpt made by stream copy. It returns a prefix and a range recipe for `media_parts.rebuild(parts, prefix, recipe)`. Reassembly checks the length and SHA-256. This in-memory method expects standard 32-bit box lengths, a final media data box, and payload runs locatable in order using blocks of up to 256 bytes. Re-encoded audio may not match.

The extraction retains the original timing and matching rules. It adds input checks, caps alignment at 50 million frame pairs, and separates file handling from performance-specific configuration. The fixtures exercise the methods independently of any concert results.
