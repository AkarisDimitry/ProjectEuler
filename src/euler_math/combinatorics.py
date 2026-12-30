"""Exact counting, continued fractions and grid paths."""

from fractions import Fraction
from heapq import heappop, heappush
from math import isqrt


def count_partitions(total: int, parts=None) -> int:
    """Count unordered unlimited combinations of positive parts summing to total."""
    if total < 0:
        raise ValueError("total must be non-negative")
    allowed = sorted(set(range(1, total + 1) if parts is None else parts))
    if any(part <= 0 for part in allowed):
        raise ValueError("parts must be positive")
    ways = [1] + [0] * total
    for part in allowed:
        for amount in range(part, total + 1):
            ways[amount] += ways[amount - part]
    return ways[total]


def sqrt_continued_fraction(value: int) -> tuple[int, tuple[int, ...]]:
    """Return the integer component and one exact period of sqrt(value)."""
    a0 = isqrt(value)
    if a0 * a0 == value:
        return a0, ()
    m, d, a = 0, 1, a0
    period = []
    while True:
        m = d * a - m
        d = (value - m * m) // d
        a = (a0 + m) // d
        period.append(a)
        if a == 2 * a0:
            return a0, tuple(period)


def convergent(coefficients) -> Fraction:
    """Evaluate a finite continued fraction exactly."""
    values = list(coefficients)
    if not values:
        raise ValueError("At least one coefficient is required")
    result = Fraction(values[-1])
    for coefficient in reversed(values[:-1]):
        result = coefficient + 1 / result
    return result


def recurring_decimal(numerator: int, denominator: int) -> tuple[str, str]:
    """Return the non-repeating and repeating parts of a rational decimal."""
    if denominator == 0:
        raise ZeroDivisionError("denominator is zero")
    negative = (numerator < 0) != (denominator < 0)
    denominator = abs(denominator)
    whole, remainder = divmod(abs(numerator), denominator)
    digits = []
    seen = {}
    while remainder and remainder not in seen:
        seen[remainder] = len(digits)
        digit, remainder = divmod(10 * remainder, denominator)
        digits.append(str(digit))
    start = seen.get(remainder, len(digits))
    prefix = ("-" if negative else "") + str(whole)
    if digits:
        prefix += "." + "".join(digits[:start])
    return prefix, "".join(digits[start:])


def maximum_triangle_path(rows) -> int:
    """Compute the maximum adjacent path sum in a triangular array."""
    triangle = [list(row) for row in rows]
    if not triangle or any(len(row) != i + 1 for i, row in enumerate(triangle)):
        raise ValueError("Expected non-empty triangular rows")
    totals = triangle[-1][:]
    for row in reversed(triangle[:-1]):
        totals = [value + max(totals[i], totals[i + 1]) for i, value in enumerate(row)]
    return totals[0]


def minimum_grid_path(grid, moves=((1, 0), (0, 1))) -> int:
    """Compute a non-negative weighted path from the top-left to bottom-right."""
    rows = [list(row) for row in grid]
    if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("Expected a non-empty rectangular grid")
    if any(value < 0 for row in rows for value in row):
        raise ValueError("Dijkstra's algorithm requires non-negative weights")
    moves = tuple(moves)
    height, width = len(rows), len(rows[0])
    goal = (height - 1, width - 1)
    best = {(0, 0): rows[0][0]}
    queue = [(rows[0][0], 0, 0)]
    while queue:
        cost, r, c = heappop(queue)
        if best[r, c] != cost:
            continue
        if (r, c) == goal:
            return cost
        for dr, dc in moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < height and 0 <= nc < width:
                next_cost = cost + rows[nr][nc]
                if next_cost < best.get((nr, nc), float("inf")):
                    best[nr, nc] = next_cost
                    heappush(queue, (next_cost, nr, nc))
    raise ValueError("Goal is unreachable with the supplied movement rules")
