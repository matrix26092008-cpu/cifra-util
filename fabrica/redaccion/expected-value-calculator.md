---
tema: calc-esperanza-matematica-en-us
titulo: What a probability distribution pays out on average
h1: Expected value calculator with variance and standard deviation
titulo_seo: Expected Value Calculator with Variance and Std Deviation
descripcion: Enter outcomes and probabilities to get the expected value, variance and standard deviation of a discrete random variable, with worked examples and limits.
entradilla: List each outcome next to its probability, and the calculator returns the long-run average along with two measures of spread.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Expected value answers a simple question: if a random process repeated over and over, what would the outcomes average? It is the mean of the probability distribution, not a prediction for any single trial.

### Weighted average first, spread second

Multiply every outcome x by its probability p and add the products. That gives E(X) = Σ x·p. For variance, take each outcome's distance from that mean, square it, weight it by p and sum: V(X) = Σ (x − E(X))²·p. The standard deviation is the square root of the variance, which brings the answer back to the original units.

### A die, then a lopsided prize

Roll a fair six-sided die. Each face from 1 to 6 has a 1/6 chance, so the expected value is 3.50, the variance is 2.92 and the standard deviation is 1.71. No face shows 3.50, which is normal for a mean.

Now picture a $1 bet that loses with probability about 0.97 and wins $35 with probability about 0.03. Its expected value is -0.03 dollars, or roughly three cents lost per play, while the variance is 34.08. A small average paired with a large variance tells you that individual results swing widely even though the long-run drift is slight.

### Other shapes to try

- Outcomes 10, 20 and 30 with probabilities 0.2, 0.5 and 0.3 give a mean of 21.00, variance of 49.00 and standard deviation of 7.00.
- A yes-or-no variable that equals 1 with probability 0.3 has mean 0.30, variance 0.21 and standard deviation 0.46.
- A sure thing, such as the value 7 with probability 1, has no spread at all: 0.00.

### Before you trust the output

The probabilities must be nonnegative and total 1. If your list adds up to less, an outcome is probably missing, often the "nothing happens" case that carries a value of zero. Keep both lists in matching order, since swapping two probabilities changes the result without triggering any obvious warning sign.

This tool covers discrete variables with a finite list of outcomes. Continuous distributions need integrals instead of sums. Also remember that the mean says nothing about how bad the worst case is, so two choices with equal expected value can carry very different risk. Compare their standard deviations before treating them as equivalent, and state the units when you report the answer in class.
