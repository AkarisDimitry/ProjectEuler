# Historical study implementations

This directory preserves the original Python, C, C++, Fortran, Go, R, Rust, CUDA and assembly study files, notebooks and reference figures. Reusable integer algorithms now live in the supported `euler_math` package. The `functions.py` compatibility module preserves the original helper names and routes the shared computations through that package.

Original source variants are retained under unique, case-insensitive names. The case collisions involving P98, P103, P105, P106 and P129 are resolved with variant suffixes. Generated executables and Python caches are available in history.

Install additional dependencies with `pip install -e ".[legacy]"`. The scripts represent individual historical experiments with language-specific dependencies and differing input conventions. The modern package is tested systematically. The archive of study implementations is retained for personal learning under the original repository license, with attribution to [Project Euler](https://projecteuler.net/).
