"""General arithmetic and English number representation."""

from itertools import combinations
from math import factorial, lcm
from operator import index


def sum_multiples(limit: int, factors) -> int:
    """Sum positive integers below limit divisible by any supplied positive factor."""
    limit = index(limit)
    factors = sorted({index(factor) for factor in factors})
    if any(factor <= 0 for factor in factors):
        raise ValueError("factors must be positive")
    if limit <= 1:
        return 0
    # Discard multiples of a previously selected factor.
    reduced = []
    for factor in factors:
        if not any(factor % smaller == 0 for smaller in reduced):
            reduced.append(factor)
    total = 0
    for size in range(1, len(reduced) + 1):
        sign = 1 if size % 2 else -1
        for group in combinations(reduced, size):
            step = lcm(*group)
            count = (limit - 1) // step
            total += sign * step * count * (count + 1) // 2
    return total


_UNITS = (
    "zero",
    "one",
    "two",
    "three",
    "four",
    "five",
    "six",
    "seven",
    "eight",
    "nine",
    "ten",
    "eleven",
    "twelve",
    "thirteen",
    "fourteen",
    "fifteen",
    "sixteen",
    "seventeen",
    "eighteen",
    "nineteen",
)
_TENS = ("", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety")


def integer_words(value: int) -> str:
    """Spell signed integers below one billion using British English conventions."""
    value = index(value)
    if abs(value) >= 10**9:
        raise ValueError("Supported absolute values are below one billion")
    if value < 0:
        return "minus " + integer_words(-value)
    if value < 20:
        return _UNITS[value]
    if value < 100:
        tens, remainder = divmod(value, 10)
        return _TENS[tens] + ("-" + _UNITS[remainder] if remainder else "")
    if value < 1000:
        hundreds, remainder = divmod(value, 100)
        return (
            _UNITS[hundreds]
            + " hundred"
            + (" and " + integer_words(remainder) if remainder else "")
        )
    scale, label = (1_000_000, " million") if value >= 1_000_000 else (1000, " thousand")
    quotient, remainder = divmod(value, scale)
    separator = " and " if 0 < remainder < 100 else " "
    return (
        integer_words(quotient)
        + label
        + (separator + integer_words(remainder) if remainder else "")
    )


def digit_sum(value: int) -> int:
    """Sum decimal digits without converting huge integers to strings."""
    value = abs(index(value))
    result = 0
    while value:
        value, digit = divmod(value, 10)
        result += digit
    return result


def factorial_digit_sum(value: int) -> int:
    """Return the sum of decimal digits in the factorial of a non-negative integer."""
    return digit_sum(factorial(index(value)))
