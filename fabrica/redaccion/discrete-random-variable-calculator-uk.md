---
tema: calc-esperanza-matematica-en-gb
titulo: Expectation and spread from a probability table
h1: Discrete random variable calculator: mean and variance
titulo_seo: Discrete random variable calculator: E(X), V(X) and SD
descripcion: Enter values and probabilities to find the mean, variance and standard deviation of a discrete random variable, with worked Advanced Higher style examples.
entradilla: Type the possible values of X alongside their probabilities to get the expectation, variance and standard deviation in one step.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

A probability table lists each value x that the variable can take and the chance p of getting it. Three quantities summarise it:

- **Mean:** E(X) = Σ x·p
- **Variance:** V(X) = Σ (x − E(X))²·p
- **Standard deviation:** σ = √V(X)

The SQA Advanced Higher Statistics course specification asks candidates to calculate the mean and standard deviation of a discrete random variable, and the variance is the step in between.

### A worked table

| x | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| p | 1/8 | 3/8 | 3/8 | 1/8 |

The mean is 1.50. The expected value of X squared is 3.00, and subtracting the square of the mean leaves a variance of 0.75. Taking the square root gives a standard deviation of 0.87.

### What the answers tell you

The mean need not be a possible outcome. A fair six-sided die has E(X) = 3.50, variance 2.92 and standard deviation 1.71.

Now suppose X is −1 most of the time and 35 with a probability of about 0.03. The expectation is −0.03, a slight average loss per trial, while the variance of 34.08 shows that individual results swing widely. A mean close to zero says nothing about how risky one go is.

For a variable that takes only 0 or 1, with 1 having probability 0.3, you get a mean of 0.30, a variance of 0.21 and a standard deviation of 0.46. If X is always 7, the mean is 7.00 and both measures of spread are 0.00.

### Entering your data

Keep the two lists in matching order and make sure the probabilities add up to 1. With values 10, 20 and 30 and probabilities 0.2, 0.5 and 0.3, you should see a mean of 21.00, a variance of 49.00 and a standard deviation of 7.00.

The calculator handles a finite list only. It does not treat continuous variables, fit a named distribution or work out the probabilities from a worded problem. It also differs from summarising raw sample data: here the probabilities are given, so there is no division by a sample size and no choice between sample and population formulae.
