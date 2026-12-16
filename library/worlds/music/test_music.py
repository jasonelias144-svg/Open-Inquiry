"""Small synthetic fixtures for the offline score tools."""

from contextlib import closing
import json
from pathlib import Path
import struct
import tempfile
from types import SimpleNamespace as Event
import unittest
import wave

import numpy as np

from align import RATE, alignment, cues, features
from media_parts import describe, rebuild
from scoretools import PlaylistReader, envelope, parse_midi, sha256


def write_wav(path, pcm):
    with wave.open(str(path), "wb") as stream:
        stream.setparams((1 if pcm.ndim == 1 else pcm.shape[1], 2, RATE, 0, "NONE", ""))
        stream.writeframes(np.asarray(pcm, dtype="<i2").tobytes())


def tones(note_seconds):
    t = np.arange(round(RATE * note_seconds)) / RATE
    notes = [np.sin(2 * np.pi * f * t) for f in (220, 330, 392, 523, 494)]
    return np.rint(np.concatenate(notes) * 12000).astype("<i2")


class ScoreTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_shared_midi_clock(self):
        meta = [Event(time=0, type="time_signature", numerator=3, denominator=4),
                Event(time=480, type="set_tempo", tempo=1000000),
                Event(time=720, type="end_of_track")]
        notes = [Event(type="note_on", time=delta, channel=0, note=67, velocity=v)
                 for delta, v in [(0, 90), (240, 80), (480, 0), (240, 0)]]
        midi = Event(tracks=[meta, notes], ticks_per_beat=480)
        self.assertEqual(parse_midi(midi), (
            [[0, 1.0, 67, 1, 0, 720, 90], [.25, 1.5, 67, 1, 240, 960, 80]],
            [(0, 3, 4)], [(480, .5, 1000000)], 2.0))

    def test_envelope(self):
        self.assertEqual(envelope([2, -2, -4, 4], 2), [50, 100])
        self.assertEqual(envelope([0, 0], 2), [0, 0])

    def test_playlist_crosses_tracks_and_repeats(self):
        a, b = self.root / "a.wav", self.root / "b.wav"
        write_wav(a, np.full(300, 100))
        write_wav(b, np.tile([0, 400], (600, 1)))
        manifest = self.root / "playlist.json"
        manifest.write_text(json.dumps({"tracks": [
            {"wav_path": p.name, "sha256": sha256(p)} for p in (a, b)]}))
        with closing(PlaylistReader(manifest, repeats=2)) as reader:
            first, second = reader.read(), reader.read()
            self.assertEqual([s["samples"] for s in first["spans"]], [300, 500])
            self.assertEqual([s["pass_number"] for s in second["spans"]], [1, 2, 2])
            np.testing.assert_array_equal(first["pcm"] * 32768, np.repeat([100, 200], [300, 500]))
            self.assertIsNone(reader.read())
        with closing(PlaylistReader(manifest, repeats=2, cursor=800)) as resumed:
            np.testing.assert_array_equal(resumed.read()["pcm"], second["pcm"])
        write_wav(a, np.full(300, 101))
        with self.assertRaisesRegex(ValueError, "hash"):
            PlaylistReader(manifest, repeats=2)

    def test_warp_identity_and_stretch(self):
        ref, take = self.root / "ref.wav", self.root / "take.wav"
        write_wav(ref, tones(.6))
        write_wav(take, tones(.72))
        a, b, median, high = alignment(ref, ref, 1600, 4096, False)
        np.testing.assert_allclose(a, b)
        self.assertLess(max(median, high), 1e-5)
        result = cues(ref, take, [.6, 1.2, 1.8, 2.4])
        for row in result["cues"]:
            self.assertAlmostEqual(row["estimate"], row["reference"] * 1.2, delta=.14)
            self.assertLessEqual(row["spread"], .2)
        with self.assertRaises(ValueError):
            cues(ref, take, [5])

    def test_excerpt_across_parts_and_a_gap(self):
        def box(name, data):
            return struct.pack(">I4s", 8 + len(data), name) + data

        a = bytes(range(256)) + b"end"
        b = b"second" * 55
        parts = [b"pre" + a[:100], a[100:] + b"gap" + b[:15], b[15:]]
        excerpt = box(b"ftyp", b"M4A ") + box(b"mdat", a + b)
        prefix, recipe = describe(parts, excerpt)
        self.assertEqual(len(recipe["chunks"]), 4)
        self.assertEqual(rebuild(parts, prefix, recipe), excerpt)
        with self.assertRaises(ValueError):
            rebuild(parts, prefix + b"extra", recipe)
        with self.assertRaises(ValueError):
            describe(parts, excerpt[:-1])

    def test_wav_validation(self):
        bad = self.root / "short.wav"
        write_wav(bad, tones(.01))
        with self.assertRaises(ValueError):
            features(bad, 1600, 4096, False)


if __name__ == "__main__":
    unittest.main()
