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
