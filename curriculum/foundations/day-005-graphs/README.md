# DAY 005 — Graphs, Coordinates, Slope and Rate of Change

**Program:** MADIVERSE × QUANTUM MEDINTELLIGENCE (QMI)  
**Date:** 16 December 2026  
**Prerequisite:** DAY 004 — functions and function notation  
**Next lesson:** DAY 006 — nonlinear functions, curves and real-world data patterns

## Learning outcomes

1. Read an ordered pair (x, y) on a Cartesian coordinate plane.
2. Build a value table for a function and plot its points.
3. Explain slope as vertical change divided by horizontal change.
4. Distinguish positive, negative, zero and undefined slope.
5. Interpret average rate of change without confusing association with causation.

## Core ideas

A point (x, y) describes a location: x is the horizontal coordinate and y is the vertical coordinate.

For the linear function y = 3x + 2, the slope is m = 3 and the vertical intercept is c = 2. Every increase of one unit in x corresponds to an increase of three units in y for this mathematical model.

For two points with different x-coordinates:

    m = (y2 - y1) / (x2 - x1)

If x2 = x1, the line is vertical and its slope is undefined.

## Run the practical

Use Python 3.10+ and run these commands from the repository root:

    python -m pip install matplotlib
    python curriculum/foundations/day-005-graphs/practical.py

The script performs assertions, then writes:
- outputs/linear_function_data.csv
- outputs/linear_function_plot.png

The output directory is generated locally when the script runs. Generated outputs are not represented as having been executed in this remote repository operation.

## Experiments

1. Change the function to y = -2x + 4. Predict the slope before running the code.
2. Change it to y = 5. Explain why the slope is zero.
3. Try two points with the same x-coordinate. Explain why the slope is undefined.
4. Choose two points from the generated table and independently calculate their slope.
5. Add a second function to the same plot and compare steepness.

## Scientific interpretation

A graph can summarize a relationship, but a graph alone does not establish a causal mechanism. In biology, medicine, neuroscience and engineering, record units, sample size, measurement method, uncertainty, data provenance and relevant confounders. This synthetic exercise is not clinical evidence.

## Completion checklist

- [ ] Install Matplotlib.
- [ ] Run the script successfully.
- [ ] Inspect the CSV and PNG.
- [ ] Complete all five experiments.
- [ ] Record one real-world example of a rate of change, including units.
- [ ] Explain why correlation does not prove causation.
