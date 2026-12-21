---
tema: calc-ahorro-objetivo-us
titulo: How much to save each month to hit a goal by a set date
h1: Savings Goal Calculator: Monthly Savings Needed
titulo_seo: Savings Goal Calculator: Monthly Amount to Save Up
descripcion: Find the monthly deposit needed to reach a savings goal in a chosen number of years, with an optional starting balance and an assumed annual return.
entradilla: Name the goal, the number of years and what you already have. The calculator tells you the monthly deposit that gets you there, with or without a return.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

A goal with a deadline, say a down payment or a car, comes down to one number: what to set aside every month. The SEC's Investor.gov site offers a savings goal tool built on the same idea, and this page applies the underlying annuity formula to your own figures.

### What you enter

- The **goal amount** in dollars.
- Your **current balance**, if any.
- The **number of years** you have.
- An **assumed annual return** in percent, which can be 0.

Deposits are assumed to be made at the **end of each month**.

### The formula

With i as the annual return divided by 12 and n as the number of months (12 times the years), the monthly deposit is:

**A = (Goal − Balance × (1 + i)^n) × i / ((1 + i)^n − 1)**

If the return is 0, the formula collapses to (Goal − Balance) / n. And if your starting balance, grown at the assumed return, already reaches the goal, the deposit needed is 0. The monthly amount is our own derivation from the compound interest formula, not a number published by the SEC.

### Reading some results

**No return.** To reach $12,000 in 5 years from scratch you need $200 a month. The total deposited is $12,000 and the interest is $0. Starting with $2,000 lowers the deposit to $166.67.

**With a return.** The more time the money has to grow, the less you have to put in:

- $10,000 in 10 years at 3 percent: $71.56 a month.
- $30,000 in 8 years from $5,000 at 4 percent: $204.73 a month.
- $100,000 in 20 years at 5 percent: $243.29 a month.

**Already there.** If you hold $20,000 and the goal is $10,000, the result is $0, and the page flags that the goal has been reached.

### Practical notes

- The return you enter is a guess. Test a few values, including 0, to see how much the answer depends on it.
- Pushing the deadline out lowers the monthly amount, but it also delays the goal.
- If the result is more than your budget allows, change one input at a time: the years, the goal or the starting balance.

### Limits

The page does not account for taxes, fees, inflation or changes in your deposits over time. It assumes one constant return and monthly compounding, so real accounts that pay interest differently can end up with a slightly different balance.
