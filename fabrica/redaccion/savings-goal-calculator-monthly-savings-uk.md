---
tema: calc-ahorro-objetivo-gb
titulo: Working backwards from a goal to a monthly savings figure
h1: Savings goal calculator: how much to save each month in pounds
titulo_seo: Savings Goal Calculator: Monthly Amount Needed in the UK
descripcion: Enter a target in pounds, what you have now, an assumed yearly return and a number of years to find the monthly sum you need to put away to get there.
entradilla: Give the target, your current savings, an annual return and a time frame in years. The calculator returns the monthly deposit that gets you to the goal.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic) a partir del encargo de la estación 5
fecha: 2026-12-21
---

You know what you want to have, and by when. What you do not know is the monthly payment that gets you there. This calculator solves for it. Type in the goal, the amount you already hold, the annual return you expect and the number of years, and it returns the amount to deposit at the end of every month.

### Solving for the deposit

Work with i, the annual return divided by 12, and n, the number of months (12 times the years). The balance you would reach with no deposits is your current savings grown at i for n months. The deposit has to cover the gap between that and your goal, spread over n months with interest:

**A = (goal − C0 × (1 + i)^n) × i ÷ ((1 + i)^n − 1)**

If the return is zero, this is just (goal − C0) ÷ n. If your current savings would reach the goal on their own, the deposit is zero and the page says the goal is already met.

### Worked examples

- **No return, from scratch.** £12,000 in 5 years needs £200 a month. If you start with £2,000, the figure drops to £166.67.
- **A modest return.** £10,000 in 10 years at 3% needs £71.56 a month.
- **Starting with a pot.** £30,000 in 8 years, with £5,000 already saved and a 4% return, calls for £204.73 a month.
- **A long horizon.** £100,000 in 20 years at 5% needs £243.29 a month.
- **Checking the loop.** Starting with £10,000, a goal of £47,526.55 in 10 years at 5% needs exactly £200 a month, which matches the answer you would get by running a future value calculation the other way round.
- **A falling balance.** £25,000 in 6 years from £1,000 with a return of minus 2% needs £355.12 a month.
- **Already covered.** If you hold £20,000 and the target is £10,000, the answer is £0.

### How to use the answer

- Treat the deposit as a plan to test, not a promise: the return is a fixed assumption, and in real life it moves.
- Try a few rates. A cautious assumption such as 0% shows the floor, and the gap to the higher figure shows how much you are relying on growth.
- Tax, fees and inflation are not included, so the goal is in cash terms.
