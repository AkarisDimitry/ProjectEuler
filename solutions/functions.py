"""Compatibility helpers for the original study scripts.

The former helper names remain available. Integer computations delegate to the
supported euler_math package, and the legacy JIT/GPU-named wrappers use the CPU.
"""

import decimal
import itertools
import math
import sys
import time
from fractions import Fraction
from functools import reduce, wraps
from math import gcd
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from numba import jit, njit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import euler_math as core

DATA = Path(__file__).resolve().parents[1] / "files"


def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} finished in {time.perf_counter() - start:.6f} s")
        return result

    return wrapper


def Fibonacci(N, init=(1, 1), Fmax=None, save=True):
    values = core.fibonacci(int(N), initial=init, maximum=Fmax)
    return np.asarray(values, dtype=np.int64 if not values or max(map(abs, values)) < 2**63 else object)


phi = core.totient
phi_jit = core.totient


def phi_2primes(p1, p2, n):
    result = int(n)
    for prime in {int(p1), int(p2)}:
        result -= result // prime
    return result


def phi_list_jit(N):
    return np.asarray([core.totient(int(value)) for value in N], dtype=np.int64)


def is_coprime(x, y):
    return gcd(x, y) == 1


def primes_calculate(N):
    return np.asarray(core.primes_below(int(N)), dtype=np.int64)


def primes_first_N(N):
    return np.asarray(core.first_primes(int(N)), dtype=np.int64)


primes_lower_N = primes_calculate


def _archive():
    return core.PrimeArchive(DATA / "primes")


def get_primes_list_max():
    return [block["last"] for block in _archive().blocks]


def primes_tree(N):
    archive = _archive()
    tree = {}
    for i, block in enumerate(archive.blocks):
        tree[block["last"]] = np.asarray(archive.read_block(i), dtype=np.int64)
        if block["last"] >= N:
            break
    return tree


def primes_load_upto(N):
    maximum = int(N)
    if maximum <= 25_000_000:
        return np.asarray(core.primes_below(maximum + 1), dtype=np.int64)
    return np.fromiter(_archive().through(maximum), dtype=np.int64)


primes_list = primes_load_upto


def factorize(N):
    return np.asarray(core.factorize(int(N)), dtype=np.int64)


factorize_big_number = factorize
factorize_big_number_cuda = factorize


def factorize_big_list_cuda(N):
    rows = [factorize(value) for value in N]
    width = max([30, *(len(row) for row in rows)])
    values = np.zeros((len(rows), width), dtype=np.int64)
    for i, row in enumerate(rows):
        values[i, :len(row)] = row
    return values


def get_all_factorizations(N):
    def products(value, minimum):
        for divisor in range(minimum, math.isqrt(value) + 1):
            if value % divisor == 0:
                for suffix in products(value // divisor, divisor):
                    yield [divisor, *suffix]
        yield [value]

    return [[], []] + [list(products(value, 2)) for value in range(2, int(N) + 1)]


is_prime = core.is_prime


def is_palindromic(N):
    text = str(N)
    return text == text[::-1]


def pascal_triangle(N):
    return [math.comb(N, k) for k in range(N + 1)]


def getDivs_sum(N):
    return core.divisor_sum(int(N))


def getDivs_sum_gpu(n):
    return core.divisor_sum(int(n), proper=True)


def getDivs_sum_list_gpu(nlist):
    return np.asarray([getDivs_sum_gpu(n) for n in nlist], dtype=np.int64)


def divisorGenerator(n):
    yield from core.divisors(int(n))


def getDivs(N):
    return set(core.divisors(int(N)))


def abundant_numbers(N):
    sums = core.proper_divisor_sums(int(N) - 1) if N > 0 else []
    return np.asarray([i for i, s in enumerate(sums) if s > i], dtype=np.int64)


def divide(number_one, number_two, decimal_place=4):
    if decimal_place < 0:
        raise ValueError("decimal_place must be non-negative")
    fraction = Fraction(number_one, number_two)
    scale = 10**decimal_place
    magnitude = abs(fraction.numerator) * scale // fraction.denominator
    whole, remainder = divmod(magnitude, scale)
    sign = "-" if fraction < 0 else ""
    return sign + str(whole) + (f".{remainder:0{decimal_place}d}" if decimal_place else "")


def period(L):
    text = str(L)
    for length in range(1, len(text) + 1):
        pattern = text[:length]
        if (pattern * ((len(text) + length - 1) // length))[:len(text)] == text:
            return pattern
    return ""


def division_period(number_one, number_two):
    prefix, repeating = core.recurring_decimal(number_one, number_two)
    print(f"{prefix} ({repeating})")


def find_period(n, d):
    _, repeating = core.recurring_decimal(n, d)
    return len(repeating), repeating


def getPeriod(n):
    return find_period(1, n)[0]


def continued_fraction(n, max_length=100):
    first, repeating = core.sqrt_continued_fraction(int(n))
    return [first, *repeating][:max_length]


def continued_fraction_period_prec(n):
    return len(core.sqrt_continued_fraction(int(n))[1])


def series2fraction(series):
    # Preserve the denominator/numerator ordering used by the original scripts.
    result = core.convergent(series)
    return result.denominator, result.numerator


def reducefract(n, d):
    result = Fraction(n, d)
    return result.numerator, result.denominator


def proper_fractions(n):
    return core.totient(int(n)) if n > 1 else 0


def numberofways(n, m):
    return core.count_partitions(int(n), range(int(m), int(n) + 1))


def squareRoot(number, precision):
    if precision < 0:
        raise ValueError("precision must be non-negative")
    scaled = math.isqrt(int(number) * 10 ** (2 * precision))
    whole, fraction = divmod(scaled, 10**precision)
    return decimal.Decimal(f"{whole}.{fraction:0{precision}d}" if precision else str(whole))


def is_square(value):
    integer = int(value)
    return value == integer and integer >= 0 and math.isqrt(integer) ** 2 == integer


is_square_prec = is_square


def is_pandigital(N):
    return sorted(str(N)) == list("123456789")


def is_pandigitalN(N):
    text = str(N)
    return len(text) <= 9 and sorted(text) == list("123456789"[:len(text)])


def is_pandigital09(N):
    return sorted(str(N)) == list("0123456789")


def is_permutation(N1, N2):
    return sorted(str(N1)) == sorted(str(N2))


anagram = is_permutation
genTriples = core.primitive_triples


def genTriples_gpu(k):
    return np.asarray(list(core.primitive_triples(k)), dtype=np.int64).reshape(-1, 3)
