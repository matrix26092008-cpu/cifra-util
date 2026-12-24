---
tema: calc-distribucion-normal-uk
titulo: Using the Normal model: heights, marks and tails
h1: Normal Distribution Calculator for A Level Maths
titulo_seo: Normal Distribution Calculator for A Level Probabilities
descripcion: Find Normal distribution probabilities from the mean and standard deviation: P(X ≤ x), P(a ≤ X ≤ b) and the standardised value z, ready for checking work.
entradilla: Enter the mean, the standard deviation and your boundaries. The page standardises the values and returns the probabilities.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-24
---

The Normal distribution is a model for quantities that cluster symmetrically around a centre. It is written X ~ N(μ, σ²), and that notation hides a classic trap: the second figure is the variance, whereas this calculator asks for the standard deviation σ. Take the square root first.

### Standardising

To move any Normal variable onto the standard one, use

z = (x − μ)/σ

Then P(X ≤ x) = Φ(z). For an interval, evaluate Φ at both standardised ends and subtract the smaller from the larger. Your own calculator can do this in distribution mode; the page is a handy second opinion, with the z values shown.

### Heights in centimetres

Take a population of heights with mean 170 cm and standard deviation 10 cm.

**Below 165 cm.** The standardised value is −0.50, and the probability is 0.31.

**Between 175 cm and 185 cm.** The ends become 0.50 and 1.50, giving a probability of 0.24.

Before accepting any answer, picture the curve and shade the region. A boundary under the mean must give a lower-tail probability smaller than 0.50, so 0.31 passes that test.

### When the interval straddles the centre

Now use a mean of 10, a standard deviation of 2 and boundaries of 8 and 14. These standardise to −1.00 and 2.00, and the area between them is 0.82. At x = 10, exactly the mean, the cumulative probability is 0.50.

Since X is continuous, P(X < x) and P(X ≤ x) are identical, and the chance of hitting one precise value is 0.00.

### Judging the model

Ask whether symmetry is plausible and whether most observations fall within a few standard deviations of the mean. Waiting times, incomes and small counts usually fail. The specification expects you to use the Normal as a model, and a model is something you should be prepared to question in a sentence or two.

The page does not carry out hypothesis tests, apply a continuity correction or work backwards from a probability to find an unknown boundary, mean or standard deviation. Output is rounded to two decimal places, which is coarser than many exam answers require, so keep your own unrounded figures until the final line.
