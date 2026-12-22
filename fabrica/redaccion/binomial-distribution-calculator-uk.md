---
tema: calc-distribucion-binomial-gb
titulo: What are the odds of no successes at all?
h1: Binomial Distribution Calculator for A Level Maths
titulo_seo: Binomial Distribution Calculator for A Level Statistics
descripcion: Binomial distribution calculator for A level: exact and cumulative probabilities, mean, variance and standard deviation for X ~ B(n, p), plus a clear bar chart.
entradilla: Set n, p and k to see P(X = k), P(X ≤ k) and P(X ≥ k) side by side, with the mean and spread of the distribution. Handy for checking revision answers.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-22
---

Exam questions usually begin with a sentence such as "X is modelled by B(n, p)". Everything that follows depends on two parameters: the number of trials and the probability of success in each. Enter them here, choose a value of k, and compare the result with your own working.

### A worked question

A factory finds that one item in ten has a scratched casing. You inspect 20 items chosen independently. What is the chance that none is scratched?

Here n = 20, p = 0.1 and k = 0. With no successes, the formula becomes very short: C(20, 0) equals 1, p raised to the power zero equals 1, and only (1 − p) raised to the power n remains. The calculator gives about **0.12**. The mean number of scratched items is 2.00, the variance 1.80 and the standard deviation about 1.34.

So a clean batch of twenty is possible but not something to count on, even though only one item in ten is faulty.

### The general formula

P(X = k) = C(n, k)·p^k·(1 − p)^(n − k)

E(X) = n·p and Var(X) = n·p·(1 − p)

### Turning the wording into inequalities

This is where marks tend to slip away.

- **No more than k** is P(X ≤ k): use the "at most" line.
- **k or more** is P(X ≥ k): use the "at least" line.
- **Fewer than k** means P(X ≤ k − 1), so lower k by one first.
- **More than k** means P(X ≥ k + 1), so raise it by one.

For a small case to test yourself, take n = 3, p = 0.5 and k = 0. "At most 0" is about 0.12, while "at least 0" is 1.00, since every outcome qualifies.

### Assumptions worth stating

In a written answer, say why the model is suitable: a fixed number of trials, two outcomes, constant probability and independence. If items are taken from a small box and not put back, the probability shifts with each draw and the binomial is only an approximation.

### What the tool does not do

It does not carry out a hypothesis test or find a critical region for you, although the cumulative figures can help you locate one by trying successive values of k. It does not apply a normal approximation either; every figure comes from the binomial terms themselves. The number of trials must be a positive whole number, p must lie between 0 and 1, and k must run from zero up to n. Results are rounded, so keep a note of the precision your question asks for.
