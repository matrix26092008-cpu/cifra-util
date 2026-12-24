---
tema: calc-distribucion-normal-us
titulo: From z-score to population percentage
h1: Normal Distribution Calculator with Z-Score and Range
titulo_seo: Normal Distribution Calculator: Probability and Z-Score
descripcion: Normal distribution calculator: enter a mean, standard deviation and cutoffs to get the z-score, P(X ≤ x) and the probability of falling between two values.
entradilla: Give it a mean and a standard deviation, then ask how much of the bell curve lies below a value or between two of them.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-24
---

A raw score means little on its own. Is 130 impressive? That depends on where the middle of the group sits and how spread out everyone is. The normal model answers with just those two facts, the mean μ and the standard deviation σ.

### Step one: the z-score

**z = (x − μ)/σ**

This counts how many standard deviations a value sits from the mean. Positive means above, negative means below. Because z has no units, you can compare results from tests that use completely different scales.

### Step two: area under the curve

The calculator converts z into Φ(z), the share of the curve to the left. For a band between two values, it subtracts one left-hand area from the other:

P(a ≤ X ≤ b) = Φ((b − μ)/σ) − Φ((a − μ)/σ)

### Worked example

Suppose scores have a mean of 100 and a standard deviation of 15.

- A score of 130 has z = 2.00.
- The proportion at or below it is 0.98.
- The range from 85 to 115 runs from z = −1.00 to z = 1.00 and holds 0.68 of the population.

To turn a proportion into a percentage, move the decimal point two places. To find the share above a cutoff instead, subtract from 1.

### A second look with the standard curve

Set the mean to 0 and the standard deviation to 1. A cutoff of 1.96 leaves 0.98 below and 0.02 above, while the band from −1.96 to 1.96 covers 0.95. Those are the figures that keep showing up when you move on to confidence intervals.

### Before you rely on it

California's standards describe using the mean and standard deviation of a data set to fit a normal curve and estimate population percentages. The word "fit" matters. Plot your data first: if the histogram is lopsided, has two humps, or is chopped off at one end, the estimate can be far off no matter how neat the output looks.

Also check that you typed a standard deviation rather than a variance. Results display with two decimals, so a value far out in a tail may read 0.00 or 1.00 even though the true probability is not exactly that. And the tool works only forward, from value to probability. It will not tell you which score marks a given percentile.
