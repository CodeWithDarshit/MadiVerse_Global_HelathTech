"""DAY 005 — Graphs, coordinates, slope, and rate of change.

Run from the repository root:
    python -m pip install matplotlib
    python curriculum/foundations/day-005-graphs/practical.py

Writes a CSV table and PNG plot to this lesson's outputs/ directory.
All example data are synthetic and educational, not clinical measurements.
"""
from __future__ import annotations

import csv
from pathlib import Path
import matplotlib.pyplot as plt

LESSON_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = LESSON_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def linear_function(x: float) -> float:
    """Return y for y = 3x + 2."""
    return 3 * x + 2


def slope(point_a: tuple[float, float], point_b: tuple[float, float]) -> float:
    """Calculate slope between two points; reject a vertical line."""
    x1, y1 = point_a
    x2, y2 = point_b
    run = x2 - x1
    if run == 0:
        raise ValueError("Slope is undefined for a vertical line.")
    return (y2 - y1) / run


def write_csv(xs: list[float], ys: list[float], path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["x", "y"])
        writer.writerows(zip(xs, ys))


def make_plot(xs: list[float], ys: list[float], path: Path) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(xs, ys, marker="o", label="y = 3x + 2")
    ax.set(title="DAY 005: Linear function", xlabel="x", ylabel="y")
    ax.axhline(0, linewidth=0.8)
    ax.axvline(0, linewidth=0.8)
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=160)
    plt.close(fig)


def run_checks() -> None:
    assert linear_function(0) == 2
    assert linear_function(2) == 8
    assert slope((1, 5), (3, 11)) == 3
    assert slope((0, 4), (2, 4)) == 0
    try:
        slope((2, 1), (2, 5))
    except ValueError:
        pass
    else:
        raise AssertionError("A vertical line must have undefined slope.")


def main() -> None:
    run_checks()
    xs = [float(x) for x in range(-5, 6)]
    ys = [linear_function(x) for x in xs]
    csv_path = OUTPUT_DIR / "linear_function_data.csv"
    plot_path = OUTPUT_DIR / "linear_function_plot.png"
    write_csv(xs, ys, csv_path)
    make_plot(xs, ys, plot_path)
    print("All DAY 005 checks passed.")
    print(f"Slope through (1, 5) and (3, 11): {slope((1, 5), (3, 11)):g}")
    print(f"CSV: {csv_path}")
    print(f"Plot: {plot_path}")


if __name__ == "__main__":
    main()
