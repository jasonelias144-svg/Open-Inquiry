"""Offline score clocks, waveform envelopes and streamed PCM frames."""

import bisect
from collections import defaultdict, deque
import hashlib
import json
from pathlib import Path
import time
import wave

import numpy as np


def parse_midi(m):
    """Use a shared tempo clock for synchronous MIDI tracks, including final rests.

    Return (notes, meters, tempi, duration). Note rows contain start and end
    seconds, pitch, track, start and end ticks, and attack velocity.
    """
    if getattr(m, "type", 1) == 2 or m.ticks_per_beat <= 0:
        raise ValueError("Expected synchronous tracks with positive ticks per beat")
    events = []
    length = 0
    for i, track in enumerate(m.tracks):
        tick = 0
        for msg in track:
            if msg.time < 0:
                raise ValueError("Negative delta time")
            tick += msg.time
            if msg.type in ("note_on", "note_off", "set_tempo", "time_signature"):
                events.append((tick, i, msg))
        length = max(tick, length)
    tempo = 500000
    last = sec = 0
    held = defaultdict(deque)
    notes, meters, tempi = [], [], []
    for tick, i, msg in sorted(events, key=lambda x: x[0]):
        sec += (tick - last) * tempo / 1e6 / m.ticks_per_beat
        last = tick
        if msg.type == "set_tempo":
            tempo = msg.tempo
            if tempo <= 0:
                raise ValueError("Invalid MIDI tempo")
            tempi.append((tick, sec, tempo))
        elif msg.type == "time_signature":
            meters.append((tick, msg.numerator, msg.denominator))
        else:
            key = (i, msg.channel, msg.note)
            if msg.type == "note_on" and msg.velocity:
                held[key].append((tick, sec, msg.velocity))
            elif held[key]:
                start, at, velocity = held[key].popleft()
                notes.append([round(at, 5), round(sec, 5), msg.note, i, start, tick, velocity])
    duration = sec + (length - last) * tempo / 1e6 / m.ticks_per_beat
    return sorted(notes), meters, tempi, duration


def envelope(samples, bins=100):
    """Summarize mono PCM16 samples as a list of relative RMS percentages."""
    values = np.asarray(samples)
    if values.ndim != 1 or bins < 1 or len(values) < bins:
        raise ValueError("Need at least one mono sample per bin")
    rms = np.array([np.sqrt(np.mean(x.astype("float64") ** 2))
                    for x in np.array_split(values, bins)])
    return np.rint(100 * rms / max(1, np.max(rms))).astype(int).tolist()


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


class PlaylistReader:
    """A PCM stream formed by exact concatenation, including cross-file frames."""

    def __init__(self, manifest, repeats, cursor=0, realtime=False, clock=None):
        self.manifest_path = Path(manifest).resolve()
        self.manifest = json.loads(self.manifest_path.read_text())
        if type(repeats) is not int or repeats < 1:
            raise ValueError("repeats must be a positive integer")
        self.repeats = repeats
        self.tracks = []
        self.starts = [0]
        self.sr = None
        for index, item in enumerate(self.manifest["tracks"]):
            path = (self.manifest_path.parent / item["wav_path"]).resolve()
            if not path.is_relative_to(self.manifest_path.parent):
                raise ValueError("Track must belong to the playlist directory")
            with wave.open(str(path), "rb") as f:
                if f.getsampwidth() != 2 or f.getcomptype() != "NONE" or f.getnchannels() not in (1, 2):
                    raise ValueError("All tracks must be uncompressed PCM16 mono/stereo WAV")
                sr, channels, samples = f.getframerate(), f.getnchannels(), f.getnframes()
            if self.sr is None:
                self.sr = sr
            if sr != self.sr or samples <= 0:
                raise ValueError("Tracks require one shared sample rate and nonempty audio")
            digest = sha256(path)
            if item.get("sha256") and digest != item["sha256"]:
                raise ValueError("Source hash mismatch")
            self.tracks.append({"id": str(item.get("id", index + 1)), "title": item.get("title", path.stem),
                                "path": str(path), "sha256": digest, "channels": channels, "samples": samples})
            self.starts.append(self.starts[-1] + samples)
        if not self.tracks or self.sr <= 10:
            raise ValueError("Empty playlist or invalid sample rate")
        self.cycle_samples = self.starts[-1]
        self.total_samples = self.cycle_samples * repeats
        self.frame_samples = round(self.sr * .05)
        if type(cursor) is not int or cursor < 0 or cursor > self.total_samples or cursor % self.frame_samples:
            raise ValueError("Cursor must be a valid full-frame boundary")
        self.cursor = cursor
        self.initial_cursor = cursor
        self.realtime = bool(realtime)
        self.clock = time if clock is None else clock
        self.wall_start = None
        self.handle = None
        self.handle_key = None
        self.identity = {"manifest_sha256": sha256(self.manifest_path), "repeats": repeats,
                         "sample_rate": self.sr, "frame_samples": self.frame_samples,
                         "cycle_samples": self.cycle_samples, "total_samples": self.total_samples,
                         "tracks": [{k: v for k, v in t.items() if k != "path"} for t in self.tracks]}

    def location(self, sample):
        """Location of a real sample (0 <= sample < total_samples)."""
        sample = min(max(0, sample), self.total_samples - 1)
        pass_index, within = divmod(sample, self.cycle_samples)
        track_index = bisect.bisect_right(self.starts, within) - 1
        return {"pass_number": pass_index + 1, "cycle_sample": within,
                "track_index": track_index, "track_id": self.tracks[track_index]["id"],
                "track_title": self.tracks[track_index]["title"],
                "track_sample": within - self.starts[track_index]}

    def read(self):
        if self.total_samples - self.cursor < self.frame_samples:
            return None
        if self.wall_start is None:
            self.wall_start = self.clock.monotonic()
        start = self.cursor
        chunks, spans = [], []
        remaining = self.frame_samples
        while remaining:
            loc = self.location(self.cursor)
            index = loc["track_index"]
            track = self.tracks[index]
            count = min(remaining, track["samples"] - loc["track_sample"])
            key = (loc["pass_number"], index)
            if key != self.handle_key:
                if self.handle:
                    self.handle.close()
                self.handle = wave.open(track["path"], "rb")
                self.handle.setpos(loc["track_sample"])
                self.handle_key = key
            raw = self.handle.readframes(count)
            if len(raw) != count * track["channels"] * 2:
                raise ValueError("Truncated WAV payload")
            pcm = np.frombuffer(raw, dtype="<i2").astype(np.float64) / 32768.
            if track["channels"] == 2:
                pcm = pcm.reshape(-1, 2).mean(axis=1)
            chunks.append(pcm)
            spans.append({**loc, "samples": count})
            self.cursor += count
            remaining -= count
        deadline = self.wall_start + (self.cursor - self.initial_cursor) / self.sr
        if self.realtime:
            delay = deadline - self.clock.monotonic()
            if delay > 0:
                self.clock.sleep(delay)
        lateness = max(0., self.clock.monotonic() - deadline) if self.realtime else None
        return {"pcm": np.concatenate(chunks), "start_sample": start, "end_sample": self.cursor,
                "spans": spans, "location": self.location(self.cursor - 1), "lateness": lateness}

    def close(self):
        if self.handle:
            self.handle.close()
        self.handle = None
        self.handle_key = None
