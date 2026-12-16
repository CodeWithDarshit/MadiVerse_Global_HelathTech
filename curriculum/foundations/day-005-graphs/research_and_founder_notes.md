# DAY 005 — Research and Founder Notes

## Research notebook

**Question:** How can a graph and a rate-of-change estimate help us understand a changing system?

**Model:** y = 3x + 2 (synthetic, deliberately simple).

**Hypothesis:** For this model, increasing x by one unit always increases y by three units.

**Method:** Calculate a table, plot the points, and estimate slope from two points.

**Expected result:** Every pair of distinct points on the line yields slope 3, subject to arithmetic precision.

**Limitations:** This is an exact mathematical function, not a noisy observation process. Real biological and clinical measurements include variability, missingness, measurement error and possible confounding.

## Cross-domain connections

- **Biology:** rate of change in a measured population or concentration over time; units and experimental conditions matter.
- **Medicine:** change in a patient-reported or laboratory measurement must be interpreted in clinical context by qualified professionals.
- **Neuroscience:** time-series signals can be plotted, but sampling rate, filtering and artifacts affect interpretation.
- **AI/ML:** a model's loss curve is a graph; its slope can describe training dynamics, but does not alone prove generalization.
- **Quantum science:** measured expectation values may be plotted against a parameter; distinguish ideal simulations from hardware measurements.
- **Semiconductors:** current-voltage curves express relationships whose slopes can have physical meaning under a specified model.

## Research discipline

For every future dataset, document:
- variable definitions and units;
- source, licensing and provenance;
- sample size and inclusion/exclusion criteria;
- missing values and preprocessing;
- uncertainty and limitations;
- whether the analysis is descriptive, predictive or causal.

Never turn an educational graph into a medical recommendation. Clinical use requires appropriate validation, governance, qualified oversight and regulatory review.

## Founder / product lens

A graph is only one component of a trustworthy product. A healthcare analytics feature also needs:
1. a clearly defined user and decision problem;
2. data quality and consent/privacy controls;
3. understandable units, context and uncertainty;
4. validation against an appropriate reference;
5. workflow integration and human accountability;
6. monitoring for drift, failure and unequal performance.

**Founder exercise:** Write a one-page product brief for a non-clinical dashboard that visualizes a user's self-entered daily activity measurements. State what it does, what it does not do, what data it stores, and how a user can correct or delete an entry.

## Interview questions

1. What does slope mean geometrically?
2. Why is the slope of a vertical line undefined?
3. What is the difference between a mathematical function and measured data?
4. Why does a correlation in a graph not establish causation?
5. What metadata would you require before interpreting a biomedical time series?

## Evidence status

This lesson is a foundational mathematics and coding exercise. No clinical dataset, clinical validation, medical device claim, or original scientific discovery is presented.
