Development
===========

Verification
------------

.. code-block:: bash

   pip install -e ".[dev,legacy,docs,examples]"
   pytest
   ruff check src tests examples
   sphinx-build -W -b html docs/source docs/_build/html

Tests compare factorization and divisors with independent references, verify the totient sieve, exact fractions, sequences, arithmetic functions, grid paths, the compressed prime archive and shared legacy helpers. The historical study implementations retain their individual dependencies and study status.

License
-------

The original Project Euler Solutions License applies to repository software. Main problem content is attributed to `Project Euler <https://projecteuler.net/>`_ under its `copyright policy <https://projecteuler.net/copyright>`_. General-purpose examples use small study inputs.
