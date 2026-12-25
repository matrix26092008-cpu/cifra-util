---
tema: calc-crecimiento-exponencial-gb
titulo: Modelling growth and decay the A level way
h1: Exponential growth and decay calculator with half-life
titulo_seo: Exponential growth and decay calculator for A level maths
descripcion: Model a quantity that rises or falls by a fixed percentage per time step. See the final value, doubling time or half-life, worked examples and model limits.
entradilla: A quick way to check modelling questions on growth and decay, from populations to drug concentrations, without losing track of the powers.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Exam questions dress the same idea in many costumes: a colony of bacteria, a sample losing activity, medicine clearing from the blood. Underneath, a quantity is multiplied by a fixed factor at every step.

### Setting up the equation
Write **N = N0(1 + r)^t** for growth and **N = N0(1 − r)^t** for decay. Here r is the percentage rate as a decimal and t the number of time steps. The rate and t must share a unit: an hourly rate needs time in hours.

To find when the amount doubles, take logarithms: t = ln 2 / ln(1 + r). For the half-life, t = ln 2 / (−ln(1 − r)).

### A decay example
A dose of 200 units falls by 20% each hour, say. After 2 hours the calculator gives 128.00, which is 72 fewer than at the start. It reaches half the original after roughly 3.11 hours. Two cuts of 20% remove less than twice the first one, since the second applies to a smaller amount.

With a 50% rate the arithmetic is easy to verify mentally: 800 is halved, halved again and halved once more, leaving 100.00 after 3 steps.

### A growth example
Put 1,000 in, grow it by 10% for 3 steps and read 1,331.00. The doubling time at that rate is about 7.27 steps. Starting from 500 with a rate of 100%, the value after 4 steps is 8,000.00.

The exponent may be a fraction. For 100 at 21% over 0.5 of a step, the answer is 110.00.

### Checking your answer
- At t = 0 you should get your starting value back: 100 stays 100.00 whatever the rate.
- With a rate of 0%, nothing changes, so 50 is still 50.00 after 10 steps.
- A decay result can approach zero but, for any rate below 100%, does not reach it.

### Limits of the model
A constant percentage is an assumption, and mark schemes often ask you to criticise it. Populations run short of space and resources; a real drug may not clear at one steady rate; radioactive decay is random at the level of individual atoms, so the curve describes a large sample. Extrapolating far beyond the data is the riskiest step of all.

If your question uses the form Ae^(kt), convert first: e^k plays the part of the multiplier for one step.
