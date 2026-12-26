---
tema: calc-coeficiente-variacion-uk
titulo: Comparing variability between two fieldwork series
h1: Coefficient of Variation Calculator for Coursework Data
titulo_seo: Coefficient of Variation Calculator for Geography Data
descripcion: A coefficient of variation calculator for comparing two data series, for instance in Advanced Higher Geography, with population and sample standard deviation.
entradilla: Type in two series of measurements to see the mean, the standard deviation and the relative variability of each, side by side.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Suppose you have collected two sets of readings whose averages are nowhere near each other. Quoting the standard deviations alone would mislead your reader, since a spread of a few units matters much more around a small average than around a large one. The coefficient of variation corrects for this.

### How it is worked out

First find the mean, x̄. Then take each value's distance from it, square those distances and add them up. Divide by n for a population, or by n − 1 for a sample, and take the square root. Finally:

**CV = (standard deviation ÷ x̄) × 100**

The answer is a percentage with no units attached.

### A worked comparison

- **First series** (2, 4, 4, 4, 5, 5, 7, 9): mean 5.00, standard deviation 2.00, CV 40.00%.
- **Second series** (48, 49, 50, 51, 52): mean 50.00, standard deviation 1.41, CV 2.83%.

Judged by the last figure on each line, the first series is clearly the less consistent one. Under the sample formula the figures rise to 42.76% and 3.16%, which does not alter that judgement. State in your write-up which version you used.

### A trap worth seeing

Take the series 7, 7, 7 against the pair 0 and 10. The first does not vary at all, giving 0.00%. The second has a mean of 5.00 and a population standard deviation of 5.00, so its CV reaches 100.00%. With the sample formula it climbs to 141.42%, which shows how strongly the choice of divisor affects very small data sets.

Values above 100% are perfectly possible: 0, 0, 0, 12 produces 173.21%.

### Interpreting your answer

A lower figure means readings cluster more tightly around their own average. It does not say why they differ, nor whether the gap between your two sites is significant; that calls for a separate statistical test. Avoid the measure where negative values occur or where the zero point is arbitrary. The calculator asks for two or more non-negative numbers per series, with a mean above zero.
