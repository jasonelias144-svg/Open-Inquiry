"""Map score cues from a rendered reference to a recording using two feature sets."""

import argparse
import ctypes as c
import json
from pathlib import Path
import wave

import numpy as np

RATE = 16000


def features(path, hop, window, chroma):
    """Triangular note filters, optionally summed by pitch class, then normalized."""
    if window < 4 or window % 2 or hop < 1:
        raise ValueError("Expected a positive hop and an even window of at least 4")
    with wave.open(str(path), "rb") as stream:
        if stream.getparams()[:3] != (1, 2, RATE):
            raise ValueError("Expected 16 kHz, mono, PCM16 WAV")
        count = stream.getnframes()
        values = np.frombuffer(stream.readframes(count), dtype="<i2")
        if len(values) != count or count < hop:
            raise ValueError("Recording is truncated or shorter than a hop")
    samples = np.pad(values.astype(np.float32) / 32768, window // 2)
    frames = np.lib.stride_tricks.sliding_window_view(samples, window)[::hop]
    f = np.fft.rfftfreq(window, 1 / RATE)
    bank = []
    for n in range(36, 101):
        hz = 440 * 2 ** ((n - 69) / 12)
        bank.append(np.maximum(0, 1 - abs(f - hz) / max(1.3 * RATE / window, hz * .034)))
    weights = np.array(bank, dtype=np.float32)
    blocks = []
    for block in np.array_split(frames, max(1, len(frames) // 400)):
        mag = abs(np.fft.rfft(block * np.hanning(window), axis=1)).astype(np.float32)
        y = np.log1p(4 * mag @ weights.T / np.maximum(weights.sum(1), 1))
        if chroma:
            y = np.stack([y[:, k::12].sum(1) for k in range(12)], axis=1)
        y -= y.mean(1, keepdims=True)
        y /= np.maximum(np.linalg.norm(y, axis=1, keepdims=True), 1e-5)
        blocks.append(y)
    return np.concatenate(blocks)


def alignment(ref, record, hop, window, chroma):
    """Return reference times, estimated recording times, median and p90 costs."""
    a = features(ref, hop, window, chroma)
    b = features(record, hop, window, chroma)
    n, m = len(a), len(b)
    if n * m > 50_000_000:
        raise ValueError("Align a shorter excerpt or increase hop size")
    costs = np.ascontiguousarray(1 - a @ b.T, dtype=np.float32)
    np.clip(costs, 0, 2, out=costs)
    rows = np.zeros(n + m, dtype=np.intc)
    cols = rows.copy()
    fn = c.CDLL(str(Path(__file__).resolve().with_name("warp.so"))).warp
    fn.restype = c.c_int
    fn.argtypes = [
        np.ctypeslib.ndpointer(dtype=np.float32, ndim=2, flags="C_CONTIGUOUS"),
        c.c_int, c.c_int, c.c_double,
        np.ctypeslib.ndpointer(dtype=np.intc, ndim=1, flags="C_CONTIGUOUS"),
        np.ctypeslib.ndpointer(dtype=np.intc, ndim=1, flags="C_CONTIGUOUS"),
    ]
    length = fn(costs, n, m, .20, rows, cols)
    if length < 1:
        raise ValueError("No finite alignment within the band or insufficient memory")
    x, y = rows[:length][::-1], cols[:length][::-1]
    local = costs[x, y]
    # Several performance frames can share a reference frame.
    avg = np.bincount(x, weights=y) / np.bincount(x)
    step = hop / RATE
    return (np.arange(len(avg)) * step, avg * step,
            float(np.median(local)), float(np.quantile(local, .9)))


def cues(reference, recording, seconds):
    """Map specified reference seconds using full-pitch and pitch-class estimates."""
    a, b, c1, d1 = alignment(reference, recording, 1600, 4096, False)
    x, y, c2, d2 = alignment(reference, recording, 1920, 4096, True)
    result = []
    for t in seconds:
        if not 0 <= t <= min(a[-1], x[-1]):
            raise ValueError("Cue outside the shared interval of reference frames")
        p, q = float(np.interp(t, a, b)), float(np.interp(t, x, y))
        result.append({"reference": t, "estimate": round((p + q) / 2, 2),
                       "spread": round(abs(p - q), 2)})
    return {"full": {"median": c1, "p90": d1},
            "chroma": {"median": c2, "p90": d2}, "cues": result}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference")
    parser.add_argument("recording")
    parser.add_argument("seconds", nargs="+", type=float)
    args = parser.parse_args()
    print(json.dumps(cues(args.reference, args.recording, args.seconds), indent=2))
