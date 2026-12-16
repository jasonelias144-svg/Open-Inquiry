"""Describe an M4A excerpt by its new header and ranges in existing byte parts."""

import hashlib
import struct


def atoms(data):
    """Read top-level boxes with ordinary, explicit 32-bit sizes."""
    offset = 0
    while offset < len(data):
        if offset + 8 > len(data):
            raise ValueError("Incomplete box header")
        size, kind = struct.unpack_from(">I4s", data, offset)
        if size < 8 or offset + size > len(data):
            raise ValueError("Unsupported or invalid box size")
        yield offset, kind, size
        offset += size


def describe(parts, excerpt):
    """Locate segments of a stream-copy excerpt in ordered source bytes."""
    boxes = list(atoms(excerpt))
    if not boxes or boxes[-1][1] != b"mdat" or boxes[-1][2] == 8:
        raise ValueError("Expected a final nonempty media data box")
    cut = boxes[-1][0] + 8
    prefix, payload = excerpt[:cut], excerpt[cut:]
    source = b"".join(parts)
    # A chapter track can interrupt the source stream. Find each next
    # matching block, then extend it by binary search before seeking again.
    chunks = []
    i = start = 0
    while i < len(payload):
        take = min(256, len(payload) - i)
        pos = source.find(payload[i:i + take], start)
        if pos < 0:
            raise ValueError("Cannot locate excerpt in source parts")
        lo, hi = take, min(len(source) - pos, len(payload) - i)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if source[pos:pos + mid] == payload[i:i + mid]:
                lo = mid
            else:
                hi = mid - 1
        total = 0
        for index, part in enumerate(parts):
            a, b = max(pos, total), min(pos + lo, total + len(part))
            if a < b:
                chunks.append({"part": index, "start": a - total, "bytes": b - a})
            total += len(part)
        start = pos + lo
        i += lo
    recipe = {"chunks": chunks, "sha256": hashlib.sha256(excerpt).hexdigest(),
              "bytes": len(excerpt)}
    if rebuild(parts, prefix, recipe) != excerpt:
        raise ValueError("Reconstruction mismatch")
    return prefix, recipe


def rebuild(parts, prefix, recipe):
    """Reassemble and check the excerpt before returning any bytes."""
    data = bytearray(prefix)
    for chunk in recipe["chunks"]:
        index, start, size = chunk["part"], chunk["start"], chunk["bytes"]
        if (not 0 <= index < len(parts) or start < 0 or size < 1
                or start + size > len(parts[index])):
            raise ValueError("Range outside source")
        data.extend(parts[index][start:start + size])
    if len(data) != recipe["bytes"] or hashlib.sha256(data).hexdigest() != recipe["sha256"]:
        raise ValueError("Reconstruction mismatch")
    return bytes(data)
