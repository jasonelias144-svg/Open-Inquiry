"""Two decaying linear systems can grow when switched periodically."""
from math import asinh, exp, isclose, log, sqrt


def cycle(gamma, beta, dwell):
    """Return the 2 by 2 transition matrix over one full cycle."""
    decay = exp(-2 * gamma * dwell)
    u = beta * dwell
    return decay, decay * u, decay * u, decay * (1 + u * u)


def growth(gamma, beta, dwell):
    """Compare the closed form to the largest eigenvalue of the product."""
    a, b, c, d = cycle(gamma, beta, dwell)
    radius = (a + d + sqrt((a - d) ** 2 + 4 * b * c)) / 2
    measured = log(radius) / (2 * dwell)
    expected = asinh(beta * dwell / 2) / dwell - gamma
    assert isclose(measured, expected, rel_tol=1e-11, abs_tol=1e-13)
    return measured


def main():
    gamma, beta = 1, 3
    lo, hi = 0.25, 4.0
    for hold in (lo, hi):
        print(f"Hold for {hold:g} units. Growth rate {growth(gamma, beta, hold):+.6f}")
    assert growth(gamma, beta, lo) > 0 > growth(gamma, beta, hi)
    for _ in range(48):
        middle = (lo + hi) / 2
        if growth(gamma, beta, middle) > 0:
            lo = middle
        else:
            hi = middle
    print(f"Neutral time per mode is approximately {hi:.6f}")


if __name__ == "__main__":
    main()
