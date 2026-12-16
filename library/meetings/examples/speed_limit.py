"""Integrate three piecewise polynomials exactly, using local time per piece."""
from fractions import Fraction as Q


def at(coefficients, t):
    return sum(c * t**i for i, c in enumerate(coefficients))


def integral(coefficients, duration):
    return sum(c * duration**(i+1) / (i+1) for i, c in enumerate(coefficients))


def slope_cost(coefficients, duration):
    derivative = [i * c for i, c in enumerate(coefficients) if i]
    return sum(a * b * duration**(i+j+1) / (i+j+1)
               for i, a in enumerate(derivative)
               for j, b in enumerate(derivative))


def measure(pieces):
    elapsed = distance = cost = last = peak = Q(0)
    for length, coefficients in pieces:
        if length < 0 or at(coefficients, Q(0)) != last:
            raise ValueError("Negative duration or jump in speed")
        elapsed += length
        distance += integral(coefficients, length)
        cost += slope_cost(coefficients, length)
        last = at(coefficients, length)
        peak = max(peak, last)
        if len(coefficients) == 3 and coefficients[2] < 0:
            vertex = -Q(coefficients[1]) / (2 * coefficients[2])
            if 0 <= vertex <= length:
                peak = max(peak, at(coefficients, vertex))
    if (elapsed, distance, last) != (1, 1, 0):
        raise ValueError("Check the total duration, distance and terminal speed")
    return peak, cost


def profiles():
    m = Q(4, 3)
    a = Q(3, 8)
    b = Q(1, 4)
    return {
        "Uncapped": [(Q(1), [0, 6, -6])],
        "Trapezoid": [(b, [0, m/b]), (1-2*b, [m]), (b, [m, -m/b])],
        "Rounded": [(a, [0, 2*m/a, -m/a**2]), (1-2*a, [m]), (a, [m, 0, -m/a**2])],
    }


if __name__ == "__main__":
    print("Profile     Peak    Cost")
    for name, pieces in profiles().items():
        peak, cost = measure(pieces)
        print(f"{name:12}{str(peak):8}{cost}")
