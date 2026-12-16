"""Lookahead in an eight-element field with modulus z^3 + z + 1.

Each integer uses its bits as polynomial coefficients, low degree first.
The four-source example and its one-source control are synthetic.
"""

from functools import reduce
from operator import xor

MODULUS = 0b1011
LOCATORS = (1, 2, 3, 5)
MAGNITUDES = (1, 1, 4, 2)


def multiply(a, b):
    product = 0
    while b:
        if b & 1:
            product ^= a
        a <<= 1
        if a & 0b1000:
            a ^= MODULUS
        b >>= 1
    return product


def invert(a):
    if a == 0:
        raise ZeroDivisionError
    result = 1
    for bit in bin(6)[2:]:
        result = multiply(result, result)
        if bit == '1':
            result = multiply(result, a)
    assert multiply(a, result) == 1
    return result


def reciprocal(coefficients):
    first = invert(coefficients[0])
    result = [first]
    for n in range(1, len(coefficients)):
        terms = (multiply(coefficients[j], result[n - j]) for j in range(1, n + 1))
        result.append(multiply(first, reduce(xor, terms, 0)))
    return result


def syndrome_sequence(locators, magnitudes):
    assert len(set(locators)) == len(magnitudes) == len(locators)
    assert all(locators) and all(magnitudes)
    moments = list(magnitudes)
    syndromes = []
    for _ in range(12):
        syndromes.append(reduce(xor, moments))
        moments = [multiply(x, m) for x, m in zip(locators, moments)]
    return syndromes


def main():
    # Work in GF(8)[t] modulo t^12. A single step inverts the series and
    # removes its first two terms. Both inputs agree on the first four terms.
    full = syndrome_sequence(LOCATORS, MAGNITUDES)
    control = syndrome_sequence((4,), (6,))
    assert full[:4] == control[:4] == [6, 5, 2, 3]
    assert control[4] == 7 and full[4] == 0
    transformed = reciprocal(full)[2:]
    finished = reciprocal(control)[2:]
    assert reciprocal(full[:4])[2:] == [0, 0]
    assert transformed[:3] == [0, 0, 6] and not any(finished)
    assert not any(reciprocal(transformed[2:])[4:])
    for label, raw, tail in (("four sources", full, transformed),
                             ("one source", control, finished)):
        print(label, "input", raw[:5], "transformed tail", tail[:3])


if __name__ == "__main__":
    main()
