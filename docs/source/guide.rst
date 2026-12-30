User guide
==========

Quick start
-----------

.. code-block:: bash

   pip install git+https://github.com/AkarisDimitry/ProjectEuler.git
   euler-math primes 30
   euler-math factor 126
   euler-math sqrt-cf 13

The core package uses Python's standard library. Install the legacy optional dependencies to explore the original study implementations. The source collection moved from scr to solutions, with unique names for case-conflicting variants.

Use :doc:`problem_index` to explore the first 100 topics with their original problem pages. The index records available historical sources. The general arithmetic API also covers multiples, English number representation and factorial digit sums.

Data
----

The compressed prime archive preserves fifty million values. Each redundant text file was validated against the corresponding ZIP before removal. The archive index records count and boundary values. Four missing public resources were restored from official Project Euler problem pages with attribution in the repository data notes.
