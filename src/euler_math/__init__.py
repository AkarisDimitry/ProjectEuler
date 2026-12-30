"""Reusable mathematical algorithms for study and experimentation."""

from .archive import PrimeArchive
from .arithmetic import digit_sum, factorial_digit_sum, integer_words, sum_multiples
from .combinatorics import (
    convergent,
    count_partitions,
    maximum_triangle_path,
    minimum_grid_path,
    recurring_decimal,
    sqrt_continued_fraction,
)
from .number_theory import (
    collatz,
    divisor_sum,
    divisors,
    factorize,
    fibonacci,
    first_primes,
    is_prime,
    primes_below,
    primitive_triples,
    proper_divisor_sums,
    totient,
    totients,
)

__all__ = [
    "PrimeArchive",
    "digit_sum",
    "factorial_digit_sum",
    "integer_words",
    "sum_multiples",
    "collatz",
    "convergent",
    "count_partitions",
    "divisor_sum",
    "divisors",
    "factorize",
    "fibonacci",
    "first_primes",
    "is_prime",
    "maximum_triangle_path",
    "minimum_grid_path",
    "primes_below",
    "primitive_triples",
    "proper_divisor_sums",
    "recurring_decimal",
    "sqrt_continued_fraction",
    "totient",
    "totients",
]
