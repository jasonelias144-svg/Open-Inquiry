"""Can two inputs share one answer on a discrete circle? A finite exercise."""
import argparse
import json
from math import isqrt


def intervals(n, turn, precision):
    """Closed intervals with descending centers. Keep the first at one turn."""
    if n < 2 or turn < 2 or precision < 1:
        raise ValueError("Use at least 2 inputs, 2 units per turn and 1 precision bit")
    numerator = (2 * turn) ** 2
    for x in range(1, n + 1):
        r = isqrt(numerator // x)
        if not (r * r * x <= numerator < (r + 1) ** 2 * x):
            raise ArithmeticError(f"Invalid integer square root at input {x}")
        center = (r + 1) // 2
        radius = r // (2 << precision)
        yield center - radius, center + radius


def gaps(rows, turn):
    """Check neighbors, then close the circle. A gap of zero means contact."""
    it = iter(rows)
    previous_low, first_high = next(it)
    minimum = None
    count = 1
    for low, high in it:
        gap = previous_low - high
        if minimum is None or gap < minimum:
            minimum = gap
            pair = [count, count + 1]
        previous_low = low
        count += 1
    if minimum is None:
        raise ValueError("At least two intervals are required")
    seam = previous_low + turn - first_high
    return dict(inputs=count, adjacent_pairs=count - 1,
                min_adjacent_gap_units=minimum, min_pair=pair,
                circular_seam_gap_units=seam, units_per_turn=turn,
                intervals="closed", every_interval_disjoint=min(minimum, seam) > 0)


def audit(n=16, turn=4096, precision=6):
    return dict(precision_bits=precision, **gaps(intervals(n, turn, precision), turn))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", default=16, type=int)
    parser.add_argument("--turn", default=4096, type=int)
    parser.add_argument("--precision", default=6, type=int)
    args = parser.parse_args()
    try:
        print(json.dumps(audit(args.inputs, args.turn, args.precision), indent=2))
    except ValueError as error:
        parser.error(str(error))
