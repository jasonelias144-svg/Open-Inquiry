"""Generate and check a toy phase correction for X = A Y modulo t^3.

Each coefficient lies in GF(8) with polynomial basis z^3 + z + 1.
Use q0 through q8 for X, q9 through q17 for Y and q18 through q23
for A's two variable coefficients. The constant coefficient of A is 1.
The optional --emit argument writes a teaching fragment to a new file.
"""
import argparse
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random

DEGREE = 3
SIZE = 3
BITS = DEGREE * SIZE
MODULUS = 0b1011
FIELD_MASK = (1 << DEGREE) - 1


def reduced_monomial(exponent):
    polynomial = 1 << exponent
    while polynomial.bit_length() > DEGREE:
        polynomial ^= MODULUS << (polynomial.bit_length() - DEGREE - 1)
    return polynomial


def correction_terms():
    # Each output bit labels its own measurement and its correction polynomial.
    terms = [[(BITS + i,)] for i in range(BITS)]
    for a in range(1, SIZE):
        for y in range(SIZE - a):
            for i, j in product(range(DEGREE), repeat=2):
                coefficient = reduced_monomial(i + j)
                wires = (2 * BITS + (a - 1) * DEGREE + i, BITS + y * DEGREE + j)
                for bit in range(DEGREE):
                    if (coefficient >> bit) & 1:
                        terms[(a + y) * DEGREE + bit].append(wires)
    return terms


def instructions(terms):
    for old_bit, monomials in enumerate(terms):
        yield f"HMR q{old_bit} b0"
        for wires in monomials:
            if len(wires) == 1:
                yield f"Z q{wires[0]} if b0"
            else:
                yield f"CZ q{wires[0]} q{wires[1]} if b0"


def field_product(left, right):
    # Reference multiplication uses shift and add.
    result = 0
    while right:
        if right & 1:
            result ^= left
        left <<= 1
        if left & (1 << DEGREE):
            left ^= MODULUS
        right >>= 1
    return result


def old_word(a, y):
    old = y
    for ai in range(1, SIZE):
        av = (a >> ((ai - 1) * DEGREE)) & FIELD_MASK
        for yi in range(SIZE - ai):
            yv = (y >> (yi * DEGREE)) & FIELD_MASK
            old ^= field_product(av, yv) << ((ai + yi) * DEGREE)
    return old


def check(terms):
    # Compare every linear and bilinear coefficient, including zeros. A bit
    # in each signature is the sign for a one-hot measurement of that old bit.
    linear = [0] * BITS
    mixed = [[0] * BITS for _ in range(BITS - DEGREE)]
    for output, monomials in enumerate(terms):
        for wires in monomials:
            if len(wires) == 1:
                linear[wires[0] - BITS] ^= 1 << output
            else:
                a, y = wires
                mixed[a - 2 * BITS][y - BITS] ^= 1 << output
    for y in range(BITS):
        assert linear[y] == old_word(0, 1 << y)
        for a in range(BITS - DEGREE):
            assert linear[y] ^ mixed[a][y] == old_word(1 << a, 1 << y)
    rng = Random(42)
    for _ in range(32):
        a, y = rng.getrandbits(BITS - DEGREE), rng.getrandbits(BITS)
        live = (a << (2 * BITS)) | (y << BITS)
        actual = 0
        for index, monomials in enumerate(terms):
            parity = sum(all((live >> w) & 1 for w in wires)
                         for wires in monomials) % 2
            actual |= parity << index
        assert actual == old_word(a, y)
    print(f"Verified {BITS} linear and {(BITS - DEGREE) * BITS} mixed bit coefficients.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", type=Path)
    options = parser.parse_args()
    terms = correction_terms()
    check(terms)
    lines = list(instructions(terms))
    print(dict(Counter(line.split()[0] for line in lines)))
    if options.emit:
        with options.emit.open("x", encoding="utf-8") as out:
            out.write("\n".join(lines) + "\n")
