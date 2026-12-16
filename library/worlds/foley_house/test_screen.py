from tempfile import TemporaryDirectory
from pathlib import Path
import unittest

import numpy as np

from . import sound
from world_visits import foley
from world_visits.replay import replay, snapshot
from world_visits.store import Store


class Screening(unittest.TestCase):
    def test_local_cuts_and_shared_chair(self):
        with TemporaryDirectory() as folder:
            db = Store(Path(folder) / "sound.db")
            ids = [db.enter(role, foley.ROOM, role, "join")["visit"] for role in foley.BRIEFS]
            for rev in range(6):
                i = rev % 2
                cue = foley.CUES[rev // 2][2]
                action = list(cue)[i if rev < 4 else 0]
                db.act(foley.ROLES[i], ids[i], rev, action)
            record = snapshot(db, foley.ROOM)
        verified = replay(record["events"], foley.ROOM)
        self.assertEqual(verified, record["verified"])
        self.assertTrue(verified["sealed"])
        tracks = [sound.soundtrack(verified["cuts"][r]) for r in foley.BRIEFS]
        a, b = tracks
        self.assertEqual(a.shape, (12 * sound.RATE, 2))
        self.assertLess(max(np.max(np.abs(track)) for track in tracks), 1)
        self.assertTrue(np.array_equal(a[: sound.RATE], b[: sound.RATE]))
        self.assertTrue(np.array_equal(a[8 * sound.RATE :], b[8 * sound.RATE :]))
        for _, at, _ in foley.CUES[:2]:
            index = round(at * sound.RATE)
            self.assertGreater(np.max(np.abs((a - b)[index : index + sound.RATE])), 0.1)

    def test_every_prop_has_sound_or_intentional_silence(self):
        for _, _, menu in foley.CUES:
            for choice in menu:
                prop = sound.prop(choice)
                self.assertTrue(np.isfinite(prop).all(), choice)
                self.assertGreater(np.max(abs(prop)), 0.01, choice)
        self.assertFalse(sound.prop(foley.SILENCE).any())
