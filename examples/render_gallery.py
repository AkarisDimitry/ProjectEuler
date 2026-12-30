"""Visualize mathematical algorithms on reproducible small study inputs."""

from pathlib import Path
from time import perf_counter

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter

from euler_math import collatz, count_partitions, primes_below, totients


def spiral_positions(size):
    grid = np.zeros((size, size), dtype=int)
    r = c = size // 2
    grid[r, c] = 1
    value, stride = 2, 1
    directions = [(0, 1), (-1, 0), (0, -1), (1, 0)]
    while value <= size * size:
        for turn, (dr, dc) in enumerate(directions):
            for _ in range(stride):
                if value > size * size:
                    return grid
                r, c = r + dr, c + dc
                grid[r, c] = value
                value += 1
            if turn % 2 == 1:
                stride += 1
    return grid


def trial_primes(limit):
    """Simple independent reference for benchmarking the sieve."""
    return [n for n in range(2, limit) if all(n % d for d in range(2, int(n**0.5) + 1))]


def main():
    output = Path(__file__).resolve().parent / "results"
    output.mkdir(exist_ok=True)
    palette = ["#a8e7d1", "#a9d6f5", "#c7b9f3", "#f8b3d1", "#ffc7ad", "#f2e1a4"]
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "text.color": "#edf1ff",
            "axes.facecolor": "#29384f",
            "axes.labelcolor": "#edf1ff",
            "axes.edgecolor": "#53647b",
            "xtick.color": "#cad8ee",
            "ytick.color": "#cad8ee",
            "grid.color": "#53647b",
            "figure.facecolor": "#202b3e",
        }
    )
    grid = spiral_positions(61)
    primes = primes_below(grid.max() + 1)
    mask = np.isin(grid, primes)
    row, col = np.where(mask)
    values = grid[row, col]
    order = np.argsort(values)
    row, col, values = row[order], col[order], values[order]
    residues = np.array([1, 5, 7, 11])
    residue_colors = dict(zip(residues, palette, strict=False))
    colors = [residue_colors.get(n % 12, palette[4]) for n in values]
    phi = np.array(totients(420))
    nums = np.arange(1, len(phi))
    sequences = [collatz(n) for n in (9, 11, 17, 25, 31, 47)]
    partitions = np.array([count_partitions(n) for n in range(61)], dtype=np.int64)

    fig, axes = plt.subplots(2, 2, figsize=(11.8, 8.2), layout="constrained")
    fig.suptitle("Mathematical patterns | exact integer algorithms", fontsize=25, fontweight="bold")
    prime_plot = axes[0, 0].scatter([], [], s=15, linewidths=0)
    axes[0, 0].set(
        xlim=(-1, 61), ylim=(61, -1), aspect="equal", title="Prime spiral | residue classes"
    )
    axes[0, 0].set_xticks([])
    axes[0, 0].set_yticks([])
    for residue, color in zip(residues, palette, strict=False):
        axes[0, 0].scatter([], [], c=color, s=18, label=f"{residue} mod 12")
    axes[0, 0].scatter([], [], c=palette[4], s=18, label="2 and 3")
    axes[0, 0].legend(
        loc="upper left", fontsize=9, facecolor="#29384f", labelcolor="#edf1ff", ncol=2
    )

    ratio = axes[0, 1].scatter([], [], s=12, alpha=0.8, c=palette[4])
    axes[0, 1].set(
        xlim=(0, 430),
        ylim=(0, 1.05),
        xlabel="Integer n",
        ylabel="φ(n) / n",
        title="Euler totient ratios | n mod 6 colors",
    )
    axes[0, 1].grid(alpha=0.2)

    lines = []
    for i, sequence in enumerate(sequences):
        (line,) = axes[1, 0].plot([], [], color=palette[i], lw=1.8, label=f"start {sequence[0]}")
        lines.append(line)
    axes[1, 0].set(
        xlim=(0, max(map(len, sequences))),
        ylim=(0.9, max(map(max, sequences)) * 1.2),
        yscale="log",
        xlabel="Iteration",
        ylabel="Value (log scale)",
        title="Collatz trajectories",
    )
    axes[1, 0].legend(
        loc="upper right", ncol=2, fontsize=9, facecolor="#29384f", labelcolor="#edf1ff"
    )
    axes[1, 0].grid(alpha=0.2)
    axes[1, 1].plot(np.arange(61), partitions, lw=2, color=palette[2], alpha=0.25)
    (part_line,) = axes[1, 1].plot([], [], lw=2.5, color=palette[0])
    part_point = axes[1, 1].scatter([], [], c=palette[3], s=50, zorder=3)
    axes[1, 1].set(
        xlim=(0, 60),
        ylim=(0.7, partitions[-1] * 1.35),
        yscale="log",
        xlabel="Integer n",
        ylabel="p(n) (log scale)",
        title="Integer partition counts",
    )
    axes[1, 1].grid(alpha=0.2)

    def update(frame):
        fraction = (frame + 1) / 72
        count = max(1, int(len(values) * fraction))
        prime_plot.set_offsets(np.column_stack((col[:count], row[:count])))
        prime_plot.set_color(colors[:count])
        axes[0, 0].set_title(f"Prime spiral | {count} primes revealed")
        count = max(1, int(len(nums) * fraction))
        ratio.set_offsets(np.column_stack((nums[:count], phi[1 : count + 1] / nums[:count])))
        ratio.set_color([palette[i % 6] for i in nums[:count]])
        for sequence, line in zip(sequences, lines, strict=True):
            stop = max(1, int(len(sequence) * fraction))
            line.set_data(np.arange(stop), sequence[:stop])
        stop = min(60, int(60 * fraction))
        part_line.set_data(np.arange(stop + 1), partitions[: stop + 1])
        part_point.set_offsets([[stop, partitions[stop]]])
        axes[1, 1].set_title(f"Integer partitions | n = {stop}")

    update(71)
    fig.savefig(output / "mathematical_patterns.png", dpi=115)
    animation = FuncAnimation(fig, update, frames=72, interval=65)
    animation.save(output / "mathematical_patterns.gif", writer=PillowWriter(fps=15), dpi=75)
    plt.close(fig)

    limit = 50_000
    start = perf_counter()
    baseline = trial_primes(limit)
    trial_seconds = perf_counter() - start
    start = perf_counter()
    optimized = primes_below(limit)
    sieve_seconds = perf_counter() - start
    assert baseline == optimized
    (output / "benchmark.csv").write_text(
        "algorithm,limit,prime_count,seconds\n"
        f"trial_division,{limit},{len(baseline)},{trial_seconds:.9f}\n"
        f"odd_sieve,{limit},{len(optimized)},{sieve_seconds:.9f}\n"
    )
    print(f"Trial division: {trial_seconds:.5f} s; odd sieve: {sieve_seconds:.5f} s")


if __name__ == "__main__":
    main()
