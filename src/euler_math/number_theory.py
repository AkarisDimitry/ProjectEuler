"""Integer algorithms for prime numbers, divisors, and arithmetic sequences."""

from collections import Counter
from math import gcd, isqrt, log
from operator import index


def primes_below(limit: int) -> list[int]:
    """Return primes strictly below limit using an odd-only Eratosthenes sieve."""
    limit = index(limit)
    if limit <= 2:
        return []
    count = limit // 2
    candidates = bytearray(b"\1") * count
    candidates[0] = 0
    for p in range(3, isqrt(limit - 1) + 1, 2):
        if candidates[p // 2]:
            start = p * p // 2
            candidates[start::p] = b"\0" * ((count - start + p - 1) // p)
    return [2] + [2 * i + 1 for i, marked in enumerate(candidates) if marked]


def first_primes(count: int) -> list[int]:
    """Return exactly count primes, including 2 when count is positive."""
    count = index(count)
    if count < 0:
        raise ValueError("count must be non-negative")
    if count == 0:
        return []
    limit = 16 if count < 6 else int(count * (log(count) + log(log(count)))) + 2
    while True:
        values = primes_below(limit)
        if len(values) >= count:
            return values[:count]
        limit *= 2


def is_prime(value: int) -> bool:
    """Exact primality test, using deterministic Miller–Rabin for 64-bit integers."""
    value = index(value)
    if value < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for prime in small:
        if value % prime == 0:
            return value == prime
    if value >= 2**64:
        return all(value % k for k in range(41, isqrt(value) + 1, 2))

    odd = value - 1
    power = 0
    while odd % 2 == 0:
        odd //= 2
        power += 1
    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        base %= value
        if base == 0:
            continue
        witness = pow(base, odd, value)
        if witness in (1, value - 1):
            continue
        for _ in range(power - 1):
            witness = pow(witness, 2, value)
            if witness == value - 1:
                break
        else:
            return False
    return True


def factorize(value: int) -> list[int]:
    """Return the prime factors of a positive integer, including multiplicity."""
    value = index(value)
    if value < 1:
        raise ValueError("factorization requires a positive integer")
    factors = []
    for prime in (2, 3):
        while value % prime == 0:
            factors.append(prime)
            value //= prime
    candidate, step = 5, 2
    if value > 1 and is_prime(value):
        return factors + [value]
    while candidate * candidate <= value:
        if value % candidate == 0:
            while value % candidate == 0:
                factors.append(candidate)
                value //= candidate
            if value > 1 and is_prime(value):
                return factors + [value]
        candidate += step
        step = 6 - step
    if value > 1:
        factors.append(value)
    return factors


def divisors(value: int) -> list[int]:
    """Return positive divisors in ascending order."""
    result = [1]
    for prime, exponent in Counter(factorize(value)).items():
        result = [previous * prime**e for previous in result for e in range(exponent + 1)]
    return sorted(result)


def divisor_sum(value: int, proper: bool = False) -> int:
    """Sum positive divisors, optionally excluding the input itself."""
    total = 1
    for prime, exponent in Counter(factorize(value)).items():
        total *= (prime ** (exponent + 1) - 1) // (prime - 1)
    return total - value if proper else total


def proper_divisor_sums(limit: int) -> list[int]:
    """Compute proper-divisor sums for all integers from zero to limit inclusive."""
    limit = index(limit)
    if limit < 0:
        raise ValueError("limit must be non-negative")
    sums = [0] * (limit + 1)
    for divisor in range(1, limit // 2 + 1):
        for multiple in range(2 * divisor, limit + 1, divisor):
            sums[multiple] += divisor
    return sums


def totient(value: int) -> int:
    """Count positive integers no greater than value that are coprime to it."""
    result = index(value)
    for prime in set(factorize(result)):
        result -= result // prime
    return result


def totients(limit: int) -> list[int]:
    """Compute Euler's totient for all 0 <= n <= limit using a sieve."""
    limit = index(limit)
    if limit < 0:
        raise ValueError("limit must be non-negative")
    values = list(range(limit + 1))
    for prime in range(2, limit + 1):
        if values[prime] == prime:
            for multiple in range(prime, limit + 1, prime):
                values[multiple] -= values[multiple] // prime
    return values


def fibonacci(count: int, initial=(0, 1), maximum=None) -> list[int]:
    """Generate an exact integer Fibonacci sequence with an optional upper cutoff."""
    count = index(count)
    if count < 0 or len(initial) != 2:
        raise ValueError("Specify a non-negative count and two initial values")
    a, b = map(index, initial)
    values = []
    for _ in range(count):
        if maximum is not None and a > maximum:
            break
        values.append(a)
        a, b = b, a + b
    return values


def collatz(value: int, max_steps: int = 10000) -> list[int]:
    """Return the observed Collatz trajectory through one, within a step limit."""
    value = index(value)
    if value < 1 or max_steps < 0:
        raise ValueError("value must be positive and max_steps non-negative")
    sequence = [value]
    for _ in range(max_steps):
        if value == 1:
            return sequence
        value = value // 2 if value % 2 == 0 else 3 * value + 1
        sequence.append(value)
    if value != 1:
        raise RuntimeError("Collatz step limit exceeded")
    return sequence


def primitive_triples(limit: int):
    """Yield primitive Pythagorean triples with hypotenuse strictly below limit."""
    for m in range(2, isqrt(max(0, limit - 1)) + 1):
        for n in range(1 + m % 2, m, 2):
            c = m * m + n * n
            if c >= limit:
                break
            if gcd(m, n) == 1:
                yield m * m - n * n, 2 * m * n, c
