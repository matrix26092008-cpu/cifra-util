---
tema: calc-coeficiente-variacion-us
titulo: Which data set varies more, relative to its mean?
h1: Coefficient of Variation Calculator for Two Data Sets
titulo_seo: Coefficient of Variation Calculator: Compare Two Samples
descripcion: Enter two lists of numbers to get each mean, standard deviation, and coefficient of variation, using population or sample formulas, and see which spreads more.
entradilla: Paste two sets of nonnegative values and get their relative spread as percentages you can compare directly.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Standard deviation is expressed in the same units as the data, so it cannot tell you on its own whether one list is noisier than another. Dividing it by the mean removes the units. The result, written here as a percent, is the coefficient of variation (CV).

### The math behind it

- Mean: x̄ = Σx / n
- Population standard deviation: σ = √( Σ(x − x̄)² / n )
- Sample standard deviation s: same sum, divided by n − 1
- Coefficient of variation: CV = standard deviation / x̄ × 100

Choose the population option when your list holds every value you care about. Choose the sample option when it is only part of a larger group.

### Walking through an example

Data set A is 2, 4, 4, 4, 5, 5, 7, 9. It averages 5.00 with a population standard deviation of 2.00, so its CV is **40.00%**.

Data set B is 48, 49, 50, 51, 52. Its mean is 50.00, its standard deviation 1.41, and its CV just 2.83%. A is far more variable for its size.

Switching to sample formulas raises the two standard deviations to 2.14 and 1.58. The CVs become 42.76% and 3.16%.

### What moves the CV and what does not

Scaling leaves it alone: the lists 10, 20, 30 and 100, 200, 300 both come out at 40.82%. Shifting does not. The pairs 1, 3 and 101, 103 share a standard deviation of 1.00, yet their CVs are 50.00% and 0.98%, because the second sits much farther from zero.

A list of identical numbers, such as 7, 7, 7, has a CV of 0.00%.

### When to be careful

The measure works for quantities where zero means "none." For temperatures on an arbitrary scale, the number changes if you change scales, which makes it meaningless. A mean close to zero inflates the CV dramatically, and a mean of exactly zero leaves it with no defined value. This tool needs at least two values in each list and does not accept negatives. It reports spread only; it does not test whether the difference between the two CVs is statistically significant.
