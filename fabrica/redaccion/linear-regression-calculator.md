---
tema: calc-regresion-lineal-us
titulo: Fit a least-squares line and read the correlation
h1: Linear regression calculator with correlation and prediction
titulo_seo: Linear Regression Calculator: Line, r and Prediction
descripcion: Paste (x, y) pairs to get the least-squares slope, intercept, correlation coefficient r, r squared and a predicted y, with a worked example and caveats.
entradilla: Type your data pairs and get the best-fit line, how tightly the points follow it, and an estimate of y for any x you choose.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

A scatter plot often shows points drifting upward or downward without falling exactly on a line. Least squares picks the single line that makes the sum of the squared vertical gaps as small as it can be.

### Where the numbers come from

First find the mean of x and the mean of y. Then measure how each point sits relative to those means:

- **Sxx** adds up the squared x deviations.
- **Syy** does the same for y.
- **Sxy** adds the products of the paired deviations.

The slope is b = Sxy / Sxx, the intercept is a = ȳ − b·x̄, and the correlation is r = Sxy divided by the square root of Sxx·Syy.

### Example with five points

Suppose a student records (1, 2), (2, 4), (3, 5), (4, 4) and (5, 5). The averages are 3 for x and 4 for y. Here Sxx equals 10 while both Sxy and Syy equal 6, so the slope is 0.6 and the intercept is 2.2. The fitted equation reads y = 2.2 + 0.6x.

The correlation works out to about 0.77, and r² is 0.6, meaning the line accounts for that share of the variation in y. Asking for a prediction at x = 6 returns 5.8.

### Reading the output

The sign of r matches the sign of the slope. Values close to 1 or −1 mean the points hug the line, and values near 0 mean a straight line explains little. That does not prove there is no pattern. The points (−1, 1), (0, 0) and (1, 1) form a clear V shape, yet their slope and r are both 0.

If every y value is identical, the line is flat and r has no meaning, because Syy is zero and you cannot divide by it. Likewise, if every x is the same, no slope can be computed at all.

### Cautions before you trust a prediction

One outlier can drag the line a long way, so plot your data and look at it. Predicting far outside the range of your x values is risky, since nothing guarantees the trend continues. A strong correlation also does not show that x causes y; both might respond to a third factor. This tool fits straight lines only. If the residuals curve in a systematic way, consider a quadratic or exponential model on a graphing calculator instead.
