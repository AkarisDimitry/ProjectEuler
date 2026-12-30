# Project Euler | Mathematical study toolkit

Reusable exact-arithmetic algorithms, a categorized study index, and the original multi-language Project Euler experiments. The supported Python package provides documented prime, divisor, sequence, partition, fraction, and path algorithms.

Maintained by Juan Manuel Lombardi.

[Documentation](https://akarisdimitry.github.io/ProjectEuler/) · [Mathematical gallery](https://akarisdimitry.github.io/ProjectEuler/gallery.html) · [Project Euler](https://projecteuler.net/)

![Animated visualization of mathematical patterns](examples/results/mathematical_patterns.gif)

## Mathematical problem dashboards

Sixteen problems represented in the historical solution archive are explored
through four four-panel figures. Each plotted series, digit map and optimal path
is computed from exact integer arithmetic or the original numerical data.

### Prime structures and divisibility

![Indexed primes, prime sums, triangular divisor records and consecutive prime sums](examples/results/problem_panels_number_theory.png)

### Sequences and digit structures

![Even Fibonacci terms, digit map of powers, Fibonacci digit threshold and modular self powers](examples/results/problem_panels_sequences.png)

### Combinatorics and optimal paths

![Lattice paths, maximum triangle route, coin combinations and integer partitions](examples/results/problem_panels_combinatorics.png)

### Geometry and weighted grids

![Pythagorean triangle, number spiral diagonals, perimeter multiplicities and minimum grid path](examples/results/problem_panels_geometry.png)

The [machine-readable results](examples/results/problem_panels.json) record the
exact answers, input dimensions and archived source files for all sixteen
studies. Regenerate all four figures with `python examples/render_problem_panels.py`
after installing the `examples` extra.

## Installation

```bash
pip install git+https://github.com/AkarisDimitry/ProjectEuler.git
euler-math primes 30
euler-math factor 126
euler-math totient 18
euler-math sqrt-cf 13
```

The Python core uses the standard library. Install the optional `legacy` extra for the historical NumPy, Matplotlib, Numba and NetworkX experiments.

## Public API

```python
from euler_math import primes_below, factorize, totients, count_partitions, recurring_decimal

print(primes_below(30))
print(factorize(126))
print(totients(12))
print(count_partitions(7, [1, 2, 3]))
print(recurring_decimal(1, 12))
```

| Module | Algorithms |
| --- | --- |
| Number theory | Odd-only prime sieve, deterministic 64-bit primality, exact factorization, divisor and totient sieves, Fibonacci, Collatz and primitive triples |
| General arithmetic | Inclusion-exclusion, British English number words and decimal digit sums |
| Combinatorics | Partition counting, continued fractions, recurring decimals, triangle and grid paths |
| Prime archive | Indexed streaming reads from 50 compressed blocks |
| Study scripts | Historical Python, C, C++, Fortran, Go, R, Rust, CUDA and assembly sources |

The prime sieve removes even candidates and composite progressions in bulk. Integer factorization and continued fractions avoid floating-point precision loss. Partition counting uses a one-dimensional dynamic-programming array. The original helper module is available under `solutions/functions.py`.

## Repository organization

- `src/euler_math/`: supported, documented Python algorithms and CLI.
- `solutions/`: original study implementations, variants and notebooks; [index](solutions/index.json).
- `files/`: mathematical data, including 50 verified compressed prime blocks. [Data sources](files/README.md).
- `examples/`: animated mathematical visualizations and measured prime benchmark.
- `tests/`: mathematical correctness, archive and legacy helper regressions.
- `docs/`: Sphinx documentation with a categorized first-100 problem index.

The original 234 source/reference files are retained under unique names. Generated executables and caches were removed from the working tree. Fifty redundant prime text files were verified against their ZIP archives, removing 518,750,000 bytes of duplicate checkout data without changing any prime values. The archive occupies 91,979,847 bytes.

## Benchmark and verification

```bash
pip install -e ".[dev,legacy,docs,examples]"
pytest
ruff check src tests examples
python examples/render_gallery.py
python examples/render_problem_panels.py
sphinx-build -W -b html docs/source docs/_build/html
```

In the included 50,000-integer example, independent trial division and the sieve both found 5,133 primes. On the local machine the sieve completed in approximately 0.64 ms versus 33.9 ms for trial division. The CSV records the measurements; timing varies by hardware.

The historical study scripts are preserved as educational experiments with varying dependencies and input conventions. The modern toolkit and shared compatibility helpers are covered by tests.

## License and attribution

The original [Project Euler Solutions License](LICENSE) regulates personal learning and private use. Main problem content and the official datasets are attributed to [Project Euler](https://projecteuler.net/) and its [copyright policy](https://projecteuler.net/copyright). The documentation focuses on general mathematical techniques and study resources.
