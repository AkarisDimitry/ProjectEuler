"""Run general mathematical algorithms with user-provided inputs."""

import argparse

from . import count_partitions, factorize, fibonacci, primes_below, sqrt_continued_fraction, totient


def main(argv=None):
    parser = argparse.ArgumentParser(description="Explore reusable exact-arithmetic algorithms.")
    parser.add_argument(
        "operation", choices=["primes", "factor", "totient", "fibonacci", "partitions", "sqrt-cf"]
    )
    parser.add_argument("value", type=int)
    args = parser.parse_args(argv)
    functions = {
        "primes": primes_below,
        "factor": factorize,
        "totient": totient,
        "fibonacci": fibonacci,
        "partitions": count_partitions,
        "sqrt-cf": sqrt_continued_fraction,
    }
    try:
        print(functions[args.operation](args.value))
    except (ValueError, TypeError) as error:
        parser.exit(1, f"euler-math: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
