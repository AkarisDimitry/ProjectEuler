import importlib.util
from pathlib import Path

import numpy as np


def test_legacy_helper_compatibility():
    path = Path(__file__).resolve().parents[1] / "solutions/functions.py"
    spec = importlib.util.spec_from_file_location("legacy_helpers", path)
    helpers = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helpers)
    assert np.array_equal(helpers.primes_first_N(4), [2, 3, 5, 7])
    assert np.array_equal(helpers.primes_load_upto(11), [2, 3, 5, 7, 11])
    assert np.array_equal(helpers.Fibonacci(6, Fmax=8), [1, 1, 2, 3, 5, 8])
    assert helpers.is_prime(13)
    assert helpers.getDivs_sum(12) == 28
    assert helpers.getDivs_sum_gpu(12) == 16
    assert helpers.series2fraction([1, 2, 2]) == (5, 7)
    assert helpers.getPeriod(8) == 0
    assert helpers.is_square(1) and not helpers.is_square(0.5)
