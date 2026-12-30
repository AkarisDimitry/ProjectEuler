Examples and gallery
====================

Mathematical patterns
---------------------

.. figure:: ../../examples/results/mathematical_patterns.gif
   :alt: Animated prime spiral, totient ratios, Collatz trajectories and partition counts
   :width: 100%

   Actual primes in a square spiral, exact Euler totient ratios, six Collatz sequences and partition counts calculated using the library.

.. code-block:: bash

   pip install -e ".[examples]"
   python examples/render_gallery.py

The example compares trial division and the odd-only sieve for 50,000 integers, verifies identical prime lists and records timings in benchmark.csv.

Sixteen archived mathematical studies
-------------------------------------

Four complementary dashboards explore sixteen first-100 problems with surviving
historical source files. The plotted quantities and annotated results are
computed from exact arithmetic and the original numerical inputs.

.. figure:: ../../examples/results/problem_panels_number_theory.png
   :alt: Prime-index growth, cumulative prime sum, triangular divisor records and consecutive prime sum
   :width: 100%

   Number theory (P7, P10, P12, P50). Exact prime sieves, running divisor records
   and consecutive prime sums.

.. figure:: ../../examples/results/problem_panels_sequences.png
   :alt: Even Fibonacci terms, the digits of a power, Fibonacci digit thresholds and modular self powers
   :width: 100%

   Sequences and digits (P2, P16, P25, P48). Exact Fibonacci terms, digit maps
   and the evolution of cumulative modular residues.

.. figure:: ../../examples/results/problem_panels_combinatorics.png
   :alt: Lattice path counts, highlighted optimum triangle path, coin combinations and partitions
   :width: 100%

   Combinatorics (P15, P18, P31, P76). Counting by dynamic programming, along
   with reconstruction of an optimum path through the archived triangle.

.. figure:: ../../examples/results/problem_panels_geometry.png
   :alt: Integer right triangle, number spiral diagonals, perimeter multiplicities and optimum weighted matrix path
   :width: 100%

   Geometry and weighted grids (P9, P28, P39, P81). Exact integer triples,
   diagonal sums and the minimum-cost route through the archived 80 × 80 matrix.

The :download:`machine-readable results <../../examples/results/problem_panels.json>`
record the exact computed answers, source files and parameters. All sixteen
results and the existence of their historical implementations are verified by
the rendering script.

.. code-block:: bash

   pip install -e ".[examples]"
   python examples/render_problem_panels.py
