---
tema: calc-tiempo-hasta-objetivo-ahorro-con-interes-gb
titulo: How many months until you hit your savings target?
h1: How long to reach a savings goal: months and years in £
titulo_seo: How Long to Reach a Savings Goal: Calculator for the UK
descripcion: Find out how many months and years it takes to reach a savings goal with a monthly deposit and an assumed annual return, with interest compounding every month.
entradilla: Enter your target, what you already have, your monthly deposit and an expected return. The calculator counts the months until the balance first reaches the goal.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic) a partir del encargo de la estación 5
fecha: 2026-12-21
---

Most savings calculators ask what you will have. This one asks the opposite question: given a target in pounds, how long will it take? You enter the goal, the amount you have already put aside, a monthly deposit and the annual return you assume. The answer comes as a number of months, also split into whole years and spare months.

### How the count works

The calculator follows your balance month by month. With i as the annual return divided by 12, the balance after m months is:

**balance(m) = C0 × (1 + i)^m + A × ((1 + i)^m − 1) ÷ i**

where C0 is what you start with and A the deposit, paid at the end of each month. The result is the first month in which the balance is at least your goal. If you have no return, the balance is C0 + A × m. If you already hold the goal, the answer is zero months. If the target cannot be reached within 100 years, the tool reports an error instead of a date.

### Worked examples

- **No interest.** To save £12,000 from nothing at £200 a month: 60 months, which is exactly 5 years. If you begin with £2,000, it takes 50 months. To save £1,200 at £100 a month takes 12.
- **With interest.** Aiming at £10,000 with £100 a month and 3%: 90 months, that is 7 years and 6 months. You will have paid in £9,000, earned £1,078.85 and reached £10,078.85.
- **A bigger plan.** £20,000 from £1,000 with £150 a month at 4% takes 104 months, and £50,000 from £5,000 with £300 a month at 5% takes 111 months.
- **Only interest.** £1,000 growing to £2,000 at 6% with nothing added takes 139 months.
- **Already there.** A goal of £1,000 when you hold £2,000 returns zero, and the page tells you the goal has been reached.
- **Negative return.** Saving £50 a month for a £5,000 goal while the money loses 2% a year takes 110 months.

### Things to bear in mind

- If the answer feels too far away, change one input at a time, such as the deposit or the goal, and compare the results.
- The return is assumed to stay constant; actual returns do not.
- Tax, fees and inflation are not included, so the target is in cash terms.
