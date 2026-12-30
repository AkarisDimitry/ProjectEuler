"""Render sixteen exact Project Euler studies in four mathematical dashboards."""

import json
from bisect import bisect_left
from itertools import accumulate
from math import comb
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap, ListedColormap
from matplotlib.patches import Polygon
from render_gallery import spiral_positions

from euler_math import (
    count_partitions,
    digit_sum,
    divisors,
    fibonacci,
    first_primes,
    is_prime,
    maximum_triangle_path,
    minimum_grid_path,
    primes_below,
    primitive_triples,
)

ROOT = Path(__file__).resolve().parents[1]
PALETTE = ["#a8e7d1", "#a9d6f5", "#c7b9f3", "#f8b3d1", "#ffc7ad", "#f2e1a4"]
INK = "#edf1ff"
MUTED = "#b9cbe2"
BACKGROUND = "#202b3e"
PANEL = "#29384f"
GRID = "#53647b"
HEAT = LinearSegmentedColormap.from_list("pastel", [PANEL, "#718fc5", PALETTE[0], PALETTE[3]])
DIGITS = ListedColormap(
    [
        "#b4e5d1",
        "#f4c0d9",
        "#a9d6f5",
        "#e8d0f5",
        "#ffe09d",
        "#a4c1f4",
        "#f9b4a5",
        "#d8ecaf",
        "#c7b9f3",
        "#ffd1b2",
    ]
)


def configure_style():
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 11,
            "text.color": INK,
            "axes.facecolor": PANEL,
            "axes.labelcolor": INK,
            "axes.edgecolor": GRID,
            "axes.titleweight": "bold",
            "xtick.color": MUTED,
            "ytick.color": MUTED,
            "grid.color": GRID,
            "grid.alpha": 0.24,
            "axes.axisbelow": True,
            "figure.facecolor": BACKGROUND,
            "savefig.facecolor": BACKGROUND,
            "legend.facecolor": PANEL,
            "legend.edgecolor": GRID,
            "legend.labelcolor": INK,
        }
    )


def make_figure(title, subtitle):
    fig, axes = plt.subplots(2, 2, figsize=(15.0, 10.0), layout="constrained")
    fig.suptitle(f"{title}\n{subtitle}", fontsize=21, fontweight="bold", color=INK)
    for axis in axes.flat:
        axis.grid(True)
    return fig, axes.flat


def panel(axis, number, title, result):
    axis.set_title(f"P{number:02d} · {title}\n{result}", loc="left", color=INK, fontsize=13, pad=10)


def finish(fig, destination):
    fig.savefig(destination, dpi=120)
    plt.close(fig)


def record(number, topic, inputs, answer, **details):
    return {"problem": number, "topic": topic, "inputs": inputs, "answer": answer, **details}


def longest_prime_sum(limit):
    primes = primes_below(limit)
    membership = set(primes)
    prefix = [0, *accumulate(primes)]
    for length in range(bisect_left(prefix, limit) - 1, 0, -1):
        for start in range(len(primes) - length + 1):
            value = prefix[start + length] - prefix[start]
            if value >= limit:
                break
            if value in membership:
                return value, primes[start : start + length]
    raise ValueError("The limit must admit a prime sum")


def triangular_divisors():
    # Sieve divisor counts; consecutive factors are coprime after removing 2.
    bound = 20_000
    divisor_counts = np.zeros(bound + 2, dtype=int)
    for value in range(1, bound + 2):
        divisor_counts[value::value] += 1
    counts = []
    for index in range(1, bound):
        a, b = (index // 2, index + 1) if index % 2 == 0 else (index, (index + 1) // 2)
        count = int(divisor_counts[a] * divisor_counts[b])
        counts.append(count)
        if count > 500:
            value = index * (index + 1) // 2
            assert len(divisors(value)) == count
            return value, index, np.asarray(counts)
    raise AssertionError("Expected triangular divisor threshold was not found")


def number_theory(output):
    fig, axes = make_figure(
        "Prime structures & divisibility", "Exact sieves, consecutive sums and divisor records"
    )
    records = []

    axis = next(axes)
    primes = np.asarray(first_primes(10_001), dtype=np.int64)
    indices = np.arange(1, len(primes) + 1)
    axis.plot(indices, primes, color=PALETTE[0], lw=2.5, label="Exact prime values")
    axis.plot(
        indices[2:],
        indices[2:] * np.log(indices[2:]),
        color=PALETTE[2],
        ls="--",
        label="n log(n) approximation",
    )
    axis.fill_between(indices, primes, alpha=0.1, color=PALETTE[0])
    axis.scatter(indices[-1], primes[-1], s=110, color=PALETTE[3], edgecolor=INK, zorder=5)
    axis.set(xlabel="Prime index", ylabel="Prime value")
    axis.legend(loc="upper left")
    panel(axis, 7, "Indexed prime growth", f"Prime #10,001 = {primes[-1]:,}")
    records.append(record(7, "Indexed primes", {"index": 10_001}, int(primes[-1])))

    axis = next(axes)
    primes = np.array(primes_below(2_000_000), dtype=np.int64)
    sums = np.cumsum(primes, dtype=np.int64)
    take = np.unique(np.linspace(0, len(primes) - 1, 1000, dtype=int))
    axis.fill_between(primes[take] / 1e6, sums[take] / 1e9, color=PALETTE[1], alpha=0.22)
    axis.plot(primes[take] / 1e6, sums[take] / 1e9, color=PALETTE[1], lw=2.6)
    axis.scatter(primes[-1] / 1e6, sums[-1] / 1e9, s=110, color=PALETTE[4], edgecolor=INK, zorder=5)
    axis.set(xlabel="Prime bound (millions)", ylabel="Cumulative sum (billions)")
    panel(axis, 10, "Cumulative prime contribution", f"{len(primes):,} primes · sum {sums[-1]:,}")
    records.append(
        record(
            10,
            "Prime summation",
            {"exclusive_limit": 2_000_000},
            int(sums[-1]),
            prime_count=len(primes),
        )
    )

    axis = next(axes)
    value, index, counts = triangular_divisors()
    indices = np.arange(1, len(counts) + 1)
    axis.scatter(indices, counts, c=counts, cmap=HEAT, s=9, alpha=0.85)
    axis.plot(
        indices,
        np.maximum.accumulate(counts),
        color=PALETTE[5],
        lw=2.2,
        label="Running divisor record",
    )
    axis.axhline(500, color=PALETTE[3], ls="--", lw=1.4, label="500-divisor threshold")
    axis.scatter(index, counts[-1], s=120, color=PALETTE[4], edgecolor=INK, zorder=5)
    axis.set(xlabel="Triangular-number index", ylabel="Positive divisor count")
    axis.legend(loc="upper left")
    panel(
        axis,
        12,
        "Divisor records of triangular numbers",
        f"T{index:,} = {value:,} · {counts[-1]} divisors",
    )
    records.append(
        record(
            12,
            "Triangular divisor threshold",
            {"minimum_divisors_exclusive": 500},
            value,
            index=index,
            divisor_count=int(counts[-1]),
        )
    )

    axis = next(axes)
    total, sequence = longest_prime_sum(1_000_000)
    partial = np.cumsum(sequence, dtype=np.int64)
    x = np.arange(1, len(sequence) + 1)
    axis.fill_between(x, partial / 1e6, alpha=0.2, color=PALETTE[2])
    axis.plot(x, partial / 1e6, color=PALETTE[2], lw=2.8)
    axis.axhline(1, color=PALETTE[4], ls="--", label="Upper bound")
    axis.scatter(x[-1], partial[-1] / 1e6, c=PALETTE[0], s=110, edgecolor=INK, zorder=5)
    axis.set(xlabel="Consecutive primes included", ylabel="Partial sum (millions)")
    axis.legend(loc="upper left")
    panel(axis, 50, "Longest consecutive prime sum", f"{total:,} = sum of {len(sequence)} primes")
    assert sum(sequence) == total and is_prime(total)
    records.append(
        record(
            50,
            "Consecutive prime sums",
            {"exclusive_limit": 1_000_000},
            total,
            length=len(sequence),
            first_prime=sequence[0],
            last_prime=sequence[-1],
        )
    )
    finish(fig, output / "problem_panels_number_theory.png")
    return records


def sequence_studies(output):
    fig, axes = make_figure(
        "Sequences & digit structures", "Exact integers, growth, parity and modular arithmetic"
    )
    records = []

    axis = next(axes)
    values = [v for v in fibonacci(50, initial=(1, 2), maximum=4_000_000)]
    positions = np.arange(1, len(values) + 1)
    even = np.array([v % 2 == 0 for v in values])
    axis.plot(positions, values, lw=2.3, color=PALETTE[1], label="Fibonacci terms")
    axis.scatter(
        positions[even],
        np.asarray(values)[even],
        color=PALETTE[3],
        s=75,
        edgecolor=INK,
        label="Even terms",
    )
    total = sum(v for v in values if v % 2 == 0)
    axis.set(xlabel="Term index", ylabel="Fibonacci value", yscale="log")
    axis.legend(loc="upper left")
    panel(axis, 2, "Even terms in exponential growth", f"Even-term sum = {total:,}")
    records.append(
        record(2, "Even Fibonacci terms", {"maximum": 4_000_000}, total, even_terms=int(even.sum()))
    )

    axis = next(axes)
    digits = np.array([int(digit) for digit in str(2**1000)])
    columns = 23
    raster = np.full(((len(digits) + columns - 1) // columns) * columns, np.nan)
    raster[: len(digits)] = digits
    raster = raster.reshape(-1, columns)
    axis.imshow(raster, cmap=DIGITS, vmin=-0.5, vmax=9.5, aspect="auto", interpolation="nearest")
    for index, value in enumerate(digits):
        row, col = divmod(index, columns)
        axis.text(col, row, str(value), color="#26384f", fontsize=7.5, ha="center", va="center")
    axis.set(xticks=[], yticks=[], xlabel="Digits in reading order; color identifies each digit")
    axis.grid(False)
    total = digit_sum(2**1000)
    panel(
        axis,
        16,
        "Digit map of the exact integer 2¹⁰⁰⁰",
        f"{len(digits)} decimal digits · digit sum {total:,}",
    )
    records.append(
        record(
            16, "Power digit sum", {"base": 2, "exponent": 1000}, total, decimal_digits=len(digits)
        )
    )

    axis = next(axes)
    values = fibonacci(5000, initial=(1, 1))
    lengths = np.array([len(str(value)) for value in values])
    index = int(np.flatnonzero(lengths >= 1000)[0]) + 1
    x = np.arange(1, index + 1)
    axis.fill_between(x, lengths[:index], color=PALETTE[0], alpha=0.14)
    axis.plot(x, lengths[:index], color=PALETTE[0], lw=2.5)
    axis.axhline(1000, color=PALETTE[3], ls="--", label="1,000-digit threshold")
    axis.scatter(index, 1000, c=PALETTE[5], s=100, edgecolor=INK, zorder=5)
    axis.set(xlabel="Fibonacci index (F₁ = F₂ = 1)", ylabel="Decimal digit count")
    axis.legend(loc="upper left")
    panel(axis, 25, "First Fibonacci term with 1,000 digits", f"Fibonacci index = {index:,}")
    records.append(record(25, "Fibonacci digit threshold", {"digits": 1000}, index))

    axis = next(axes)
    modulo = 10**10
    checkpoints = []
    residue = 0
    for k in range(1, 1001):
        residue = (residue + pow(k, k, modulo)) % modulo
        if k % 5 == 0:
            checkpoints.append(residue)
    digit_matrix = np.array([[int(char) for char in f"{value:010d}"] for value in checkpoints]).T
    axis.imshow(
        digit_matrix,
        cmap=DIGITS,
        aspect="auto",
        vmin=-0.5,
        vmax=9.5,
        interpolation="nearest",
        extent=(5, 1000, 9.5, -0.5),
    )
    axis.set(
        xlabel="Series endpoint (sampled every 5 terms)",
        ylabel="Digit position",
        yticks=[0, 2, 4, 6, 8, 9],
        yticklabels=[1, 3, 5, 7, 9, 10],
    )
    axis.grid(False)
    panel(
        axis,
        48,
        "Trailing digits of cumulative self powers",
        f"Final ten-digit residue = {residue:010d}",
    )
    records.append(record(48, "Self powers", {"terms": 1000, "modulus": modulo}, residue))
    finish(fig, output / "problem_panels_sequences.png")
    return records


def triangle_path(triangle):
    totals = list(triangle[-1])
    decisions = []
    for row in reversed(triangle[:-1]):
        choice = [i + int(totals[i + 1] > totals[i]) for i in range(len(row))]
        decisions.append(choice)
        totals = [value + totals[child] for value, child in zip(row, choice, strict=True)]
    route = [0]
    for choices in reversed(decisions):
        route.append(choices[route[-1]])
    return totals[0], route


def combinatorics(output):
    fig, axes = make_figure(
        "Combinatorics & optimal paths", "Exact counting and dynamic-programming decisions"
    )
    records = []

    axis = next(axes)
    paths = np.array([[comb(r + c, r) for c in range(21)] for r in range(21)], dtype=np.int64)
    image = axis.imshow(np.log10(paths), cmap=HEAT, origin="lower", aspect="equal")
    axis.scatter([0, 20], [0, 20], color=[PALETTE[5], PALETTE[3]], s=75, edgecolor=INK)
    axis.set(
        xlabel="Horizontal steps",
        ylabel="Vertical steps",
        xticks=[0, 5, 10, 15, 20],
        yticks=[0, 5, 10, 15, 20],
    )
    axis.grid(False)
    fig.colorbar(image, ax=axis, shrink=0.76, label="log₁₀(path count)")
    total = int(paths[-1, -1])
    panel(axis, 15, "Monotone lattice path counting", f"20 × 20 grid · {total:,} paths")
    records.append(record(15, "Lattice paths", {"width": 20, "height": 20}, total))

    axis = next(axes)
    triangle = [
        [int(value) for value in line.split()]
        for line in (ROOT / "files/problem18.txt").read_text().splitlines()
        if line.strip()
    ]
    total, route = triangle_path(triangle)
    coords = np.array(
        [(c - (r / 2), -r, value) for r, row in enumerate(triangle) for c, value in enumerate(row)]
    )
    axis.scatter(
        coords[:, 0],
        coords[:, 1],
        c=coords[:, 2],
        cmap=HEAT,
        s=225,
        edgecolors=PANEL,
        linewidths=0.4,
    )
    px = [col - r / 2 for r, col in enumerate(route)]
    py = [-r for r in range(len(route))]
    axis.plot(px, py, color=PALETTE[5], lw=2.7, zorder=3)
    axis.scatter(px, py, s=245, facecolors="none", edgecolors=PALETTE[5], linewidths=1.8, zorder=4)
    for x, y, value in coords:
        axis.text(
            x,
            y,
            f"{int(value):02d}",
            color=INK if value < 50 else "#202b3e",
            ha="center",
            va="center",
            fontsize=7.3,
            zorder=5,
        )
    axis.set(xlim=(-8, 8), ylim=(-15, 1), xticks=[], yticks=[], aspect="equal")
    axis.grid(False)
    assert total == maximum_triangle_path(triangle)
    panel(axis, 18, "Maximum-weight triangle path", f"15 rows · optimal sum {total:,}")
    records.append(
        record(
            18,
            "Maximum triangle path",
            {"data": "files/problem18.txt"},
            total,
            selected_values=[triangle[r][col] for r, col in enumerate(route)],
        )
    )

    axis = next(axes)
    coins = [1, 2, 5, 10, 20, 50, 100, 200]
    amounts = np.arange(201)
    for size, color in zip((2, 4, 6, 8), PALETTE, strict=False):
        values = [count_partitions(int(amount), coins[:size]) for amount in amounts]
        axis.plot(amounts, values, lw=2.2, color=color, label=f"First {size} denominations")
    total = count_partitions(200, coins)
    axis.scatter(200, total, color=PALETTE[5], edgecolor=INK, s=100, zorder=5)
    axis.set(xlabel="Target amount (integer units)", ylabel="Unordered combinations", yscale="log")
    axis.legend(loc="upper left", fontsize=9)
    panel(axis, 31, "Coin-denomination combinations", f"200 units · {total:,} combinations")
    records.append(record(31, "Coin sums", {"amount": 200, "denominations": coins}, total))

    axis = next(axes)
    indices = np.arange(2, 101)
    partition_counts = np.array([count_partitions(int(n)) - 1 for n in indices])
    axis.fill_between(indices, partition_counts, color=PALETTE[2], alpha=0.2)
    axis.plot(indices, partition_counts, color=PALETTE[2], lw=2.6)
    axis.scatter(100, partition_counts[-1], color=PALETTE[4], edgecolor=INK, s=100, zorder=5)
    axis.set(
        xlabel="Integer to partition", ylabel="Partitions with ≥2 positive parts", yscale="log"
    )
    total = int(partition_counts[-1])
    panel(axis, 76, "Growth of integer partitions", f"p(100) − 1 = {total:,}")
    records.append(record(76, "Integer summations", {"integer": 100, "minimum_parts": 2}, total))
    finish(fig, output / "problem_panels_combinatorics.png")
    return records


def weighted_path(grid):
    costs = grid.astype(np.int64).copy()
    costs[0, :] = np.cumsum(grid[0, :])
    costs[:, 0] = np.cumsum(grid[:, 0])
    for row in range(1, grid.shape[0]):
        for col in range(1, grid.shape[1]):
            costs[row, col] = grid[row, col] + min(costs[row - 1, col], costs[row, col - 1])
    r, c = grid.shape[0] - 1, grid.shape[1] - 1
    route = [(r, c)]
    while r or c:
        if c == 0 or (r and costs[r - 1, c] <= costs[r, c - 1]):
            r -= 1
        else:
            c -= 1
        route.append((r, c))
    route.reverse()
    return int(costs[-1, -1]), route


def geometry_studies(output):
    fig, axes = make_figure(
        "Geometry & weighted grids", "Integer geometry, diagonal structure and optimal routes"
    )
    records = []

    axis = next(axes)
    triples = []
    for a, b, c in primitive_triples(1001):
        if 1000 % (a + b + c) == 0:
            multiplier = 1000 // (a + b + c)
            legs = sorted((a * multiplier, b * multiplier))
            triples.append((*legs, c * multiplier))
    assert len(triples) == 1
    a, b, c = triples[0]
    axis.add_patch(
        Polygon(
            [(0, 0), (b, 0), (0, a)],
            closed=True,
            facecolor=PALETTE[1],
            edgecolor=PALETTE[0],
            alpha=0.35,
            lw=2.5,
        )
    )
    axis.plot([0, b, 0, 0], [0, 0, a, 0], lw=2.8, color=PALETTE[0])
    axis.plot([0, 18, 18], [18, 18, 0], color=PALETTE[5], lw=1.8)
    axis.text(b / 2, -18, str(b), color=PALETTE[5], ha="center", fontsize=13)
    axis.text(-20, a / 2, str(a), color=PALETTE[5], va="center", ha="right", fontsize=13)
    axis.text(b * 0.52, a * 0.55, str(c), color=INK, fontsize=13, rotation=-27, ha="center")
    axis.set(xlim=(-45, b + 25), ylim=(-35, a + 35), aspect="equal", xticks=[], yticks=[])
    axis.grid(False)
    total = a * b * c
    panel(axis, 9, "Integer right triangle of perimeter 1,000", f"{a} × {b} × {c} = {total:,}")
    records.append(record(9, "Pythagorean triplet", {"perimeter": 1000}, total, sides=[a, b, c]))

    axis = next(axes)
    grid = spiral_positions(25)
    diagonal = np.eye(len(grid), dtype=bool) | np.fliplr(np.eye(len(grid), dtype=bool))
    axis.imshow(grid, cmap=HEAT, aspect="equal", interpolation="nearest")
    r, c = np.where(diagonal)
    axis.scatter(c, r, marker="s", facecolors="none", edgecolors=PALETTE[5], linewidths=1, s=26)
    axis.set(xticks=[], yticks=[], xlabel="25 × 25 detail; highlighted diagonal entries")
    axis.grid(False)
    result = 1 + sum(4 * (2 * k + 1) ** 2 - 12 * k for k in range(1, 501))
    assert int(grid[diagonal].sum()) == 1 + sum(4 * (2 * k + 1) ** 2 - 12 * k for k in range(1, 13))
    panel(axis, 28, "Square number spiral diagonals", f"1,001 × 1,001 diagonal sum = {result:,}")
    records.append(record(28, "Spiral diagonal sum", {"side": 1001}, result))

    axis = next(axes)
    counts = np.zeros(1001, dtype=int)
    for a, b, c in primitive_triples(1001):
        perimeter = a + b + c
        if perimeter <= 1000:
            counts[perimeter::perimeter] += 1
    perimeter = int(np.argmax(counts))
    x = np.flatnonzero(counts)
    axis.vlines(x, 0, counts[x], colors=PALETTE[1], alpha=0.38, lw=0.8)
    axis.scatter(x, counts[x], s=11, c=counts[x], cmap=HEAT, alpha=0.9)
    axis.scatter(perimeter, counts[perimeter], s=120, c=PALETTE[3], edgecolor=INK, zorder=5)
    axis.set(xlabel="Integer perimeter", ylabel="Distinct right triangles", ylim=(0, 9.2))
    panel(
        axis,
        39,
        "Perimeter multiplicity",
        f"Perimeter {perimeter} supports {counts[perimeter]} triangles",
    )
    records.append(
        record(
            39,
            "Right-triangle multiplicities",
            {"maximum_perimeter": 1000},
            perimeter,
            triangles=int(counts[perimeter]),
        )
    )

    axis = next(axes)
    weights = np.loadtxt(ROOT / "files/problem81.txt", delimiter=",", dtype=np.int64)
    total, route = weighted_path(weights)
    assert total == minimum_grid_path(weights.tolist())
    image = axis.imshow(weights, cmap=HEAT, aspect="equal", interpolation="nearest")
    coordinates = np.array(route)
    axis.plot(coordinates[:, 1], coordinates[:, 0], color=BACKGROUND, lw=3.4, alpha=0.75)
    axis.plot(coordinates[:, 1], coordinates[:, 0], color=PALETTE[5], lw=1.9)
    axis.scatter(
        [0, weights.shape[1] - 1],
        [0, weights.shape[0] - 1],
        c=[PALETTE[0], PALETTE[3]],
        edgecolor=INK,
        s=55,
        zorder=4,
    )
    axis.grid(False)
    axis.set(
        xlabel="Matrix column",
        ylabel="Matrix row",
        xticks=[0, 20, 40, 60, 79],
        yticks=[0, 20, 40, 60, 79],
    )
    fig.colorbar(image, ax=axis, shrink=0.76, label="Cell weight")
    panel(axis, 81, "Minimum-weight monotone grid path", f"80 × 80 matrix · optimal cost {total:,}")
    records.append(
        record(
            81,
            "Weighted grid path",
            {"data": "files/problem81.txt", "moves": ["right", "down"]},
            total,
            visited_cells=len(route),
        )
    )
    finish(fig, output / "problem_panels_geometry.png")
    return records


def main():
    configure_style()
    output = ROOT / "examples/results"
    output.mkdir(parents=True, exist_ok=True)
    groups = {
        "number_theory": number_theory(output),
        "sequences": sequence_studies(output),
        "combinatorics": combinatorics(output),
        "geometry": geometry_studies(output),
    }
    expected = {
        7: 104743,
        10: 142913828922,
        12: 76576500,
        50: 997651,
        2: 4613732,
        16: 1366,
        25: 4782,
        48: 9110846700,
        15: 137846528820,
        18: 1074,
        31: 73682,
        76: 190569291,
        9: 31875000,
        28: 669171001,
        39: 840,
        81: 427337,
    }
    index = {
        row["number"]: row
        for row in json.loads((ROOT / "solutions/index.json").read_text())["first_100"]
    }
    for entries in groups.values():
        assert len(entries) == 4
        for entry in entries:
            problem = entry["problem"]
            assert entry["answer"] == expected[problem], (problem, entry["answer"])
            source_files = index[problem]["source_files"]
            assert source_files and all(
                (ROOT / "solutions" / name).is_file() for name in source_files
            )
            entry["source_files"] = source_files
    (output / "problem_panels.json").write_text(
        json.dumps(groups, indent=2, ensure_ascii=False) + "\n"
    )
    print(
        "Rendered four four-panel dashboards; verified sixteen exact results and their archived sources."
    )


if __name__ == "__main__":
    main()
