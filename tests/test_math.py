from fractions import Fraction
from math import gcd, prod
from pathlib import Path

import pytest

from euler_math import (
    PrimeArchive,
    collatz,
    convergent,
    count_partitions,
    divisor_sum,
    divisors,
    factorize,
    fibonacci,
    first_primes,
    is_prime,
    maximum_triangle_path,
    minimum_grid_path,
    primes_below,
    primitive_triples,
    proper_divisor_sums,
    recurring_decimal,
    sqrt_continued_fraction,
    totient,
    totients,
)


def test_primes_and_factors():
    assert primes_below(2) == []
    assert primes_below(11) == [2, 3, 5, 7]
    assert first_primes(6) == [2, 3, 5, 7, 11, 13]
    for value in range(1, 500):
        factors = factorize(value)
        assert prod(factors) == value
        assert all(is_prime(p) for p in factors)
        assert is_prime(value) == (len(factors) == 1)
    assert is_prime(2**61 - 1)
    assert not is_prime(341550071728321)


def test_divisor_and_totient_sieves():
    sums, phi = proper_divisor_sums(200), totients(200)
    for n in range(1, 201):
        expected = [k for k in range(1, n + 1) if n % k == 0]
        assert divisors(n) == expected
        assert sums[n] == divisor_sum(n, proper=True) == sum(expected[:-1])
        assert phi[n] == totient(n) == sum(gcd(k, n) == 1 for k in range(1, n + 1))


def test_exact_sequences_and_partitions():
    assert fibonacci(7) == [0, 1, 1, 2, 3, 5, 8]
    assert fibonacci(100)[-1] > 2**63
    assert fibonacci(20, maximum=8)[-1] == 8
    assert collatz(6) == [6, 3, 10, 5, 16, 8, 4, 2, 1]
    assert count_partitions(7, [1, 2, 3]) == 8
    assert count_partitions(0) == 1
    triples = list(primitive_triples(20))
    assert (3, 4, 5) in triples
    assert all(a * a + b * b == c * c and gcd(a, b) == 1 and c < 20 for a, b, c in triples)


def test_fractions_and_grid():
    assert sqrt_continued_fraction(3) == (1, (1, 2))
    assert sqrt_continued_fraction(9) == (3, ())
    assert convergent([1, 2, 2]) == Fraction(7, 5)
    assert recurring_decimal(1, 12) == ("0.08", "3")
    assert recurring_decimal(3, 8) == ("0.375", "")
    assert maximum_triangle_path([[4], [2, 3], [7, 1, 5]]) == 13
    assert minimum_grid_path([[1, 9], [2, 3]]) == 6
    with pytest.raises(ValueError):
        minimum_grid_path([[1, -2]])


def test_archive():
    archive = PrimeArchive(Path(__file__).resolve().parents[1] / "files/primes")
    assert len(archive.blocks) == 50
    assert sum(block["count"] for block in archive.blocks) == 50_000_000
    assert list(archive.through(19)) == primes_below(20)


def test_general_arithmetic():
    from euler_math import digit_sum, factorial_digit_sum, integer_words, sum_multiples

    assert sum_multiples(12, [2, 3, 6]) == sum(n for n in range(12) if n % 2 == 0 or n % 3 == 0)
    assert integer_words(342) == "three hundred and forty-two"
    assert integer_words(1021) == "one thousand and twenty-one"
    assert digit_sum(-874) == 19
    assert factorial_digit_sum(6) == 9
