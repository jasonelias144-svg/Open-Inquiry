"""One set of 64 words with several different structures."""
from collections import Counter

WORDS = range(64)
MODULUS = 0b1000011  # z**6 + z + 1 over the two-element field


def rotate(x):
    return (x << 1) % 64 | x >> 5


def reverse(x):
    return int(f"{x:06b}"[::-1], 2)


def orbits(*generators):
    unseen = set(WORDS)
    while unseen:
        orbit = {min(unseen)}
        todo = list(orbit)
        while todo:
            x = todo.pop()
            for transform in generators:
                y = transform(x)
                if y not in orbit:
                    todo.append(y)
                    orbit.add(y)
        unseen.difference_update(orbit)
        yield orbit


def product(x, y):
    """Multiply polynomial coordinates, reducing after each shift."""
    result = 0
    while y:
        if y & 1:
            result ^= x
        x <<= 1
        if x & 64:
            x ^= MODULUS
        y >>= 1
    return result


def mismatch(transform):
    """First witness that a relabeling does not preserve multiplication."""
    for x in WORDS:
        for y in WORDS:
            left = transform(product(x, y))
            right = product(transform(x), transform(y))
            if left != right:
                return x, y, left, right
    return None


if __name__ == "__main__":
    blocks = list(orbits(rotate))
    print("Rotation orbits", len(blocks))
    print("Words by period", dict(sorted(Counter(len(o) for o in blocks for _ in o).items())))
    print("Rotation, reversal and complement orbits",
          len(list(orbits(rotate, reverse, lambda x: 63 ^ x))))
    print("Reversal witness (x, y, S(xy), S(x)S(y))", mismatch(reverse))
    print("Squaring witness", mismatch(lambda x: product(x, x)))
