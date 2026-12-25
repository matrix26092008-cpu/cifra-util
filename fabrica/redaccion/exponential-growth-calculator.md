---
tema: calc-crecimiento-exponencial-us
titulo: Constant percent change, period after period
h1: Exponential growth calculator with doubling time and half-life
titulo_seo: Exponential growth calculator: doubling time and half-life
descripcion: Project a quantity that grows or shrinks by the same percent each period, and find its doubling time or half-life. Formula, worked examples and caveats.
entradilla: Enter a starting amount, a percent rate and a number of periods. You get the final value, the change and how long it takes to double or halve.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Adding the same amount every period is linear. Multiplying by the same factor every period is exponential, and that second pattern is what this tool handles.

### The model
**N = N0 · (1 ± r)^t**

N0 is where you start, r is the rate written as a decimal, and t counts periods. Use plus for growth and minus for decay. The periods can be years, hours or anything else, as long as the rate is stated per that same unit.

Doubling time is ln 2 divided by ln(1 + r). Half-life is ln 2 divided by −ln(1 − r).

### Growth, step by step
Start with 1,000 and grow it by 10 percent for 3 periods. The factor is 1.10, so the result is 1,000 × 1.1 × 1.1 × 1.1 = 1,331.00, a gain of 331.00. Notice that three increases of 10 percent give more than three times the first gain of one step, because each step builds on the last. At this pace the quantity doubles in about 7.27 periods.

A rate of 100 percent makes the idea vivid: 500 becomes 8,000.00 after 4 periods, sixteen times over, doubling each time.

### Decay works the same way, downward
Take 800 losing 50 percent per period. After 3 periods, 100.00 remains, and the half-life is exactly 1.00 period. With a gentler loss, 200 shrinking by 20 percent ends at 128.00 after 2 periods, and needs about 3.11 periods to fall to half.

### Fractional periods
The exponent does not have to be whole. An amount of 100 growing at 21 percent for half a period reaches 110.00, since the square root of 1.21 is 1.1. That is not the same as half of the increase.

### Where the model stops
- The rate is held fixed. Real investments, populations and prices wander from one period to the next.
- Nothing limits growth here. Populations facing scarce food or space tend to level off, which calls for a logistic model instead.
- A zero rate leaves 50 at 50.00 forever, and then there is no doubling time to speak of.
- Continuous compounding with the constant e is a different formula; convert your rate before comparing answers.

When you project far ahead, small changes in r matter enormously. Run the calculation twice, with a cautious rate and a hopeful one, and read the gap between them.
