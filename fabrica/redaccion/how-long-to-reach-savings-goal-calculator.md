---
tema: calc-tiempo-hasta-objetivo-ahorro-con-interes-us
titulo: How many months until your savings reach the target?
h1: How Long to Reach a Savings Goal: Months and Years Needed
titulo_seo: How Long to Reach a Savings Goal? Months and Years
descripcion: Enter your target, what you have saved, a monthly deposit and an assumed yearly return to see the months and years until the balance reaches your goal.
entradilla: Tell the calculator your goal, your current balance, your monthly deposit and a yearly return, and it counts the months until the balance first reaches the target.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Most savings tools start from a date and ask what you must put aside. This one runs the other way around: you already know what you can deposit each month, and you want to know **when** the pot will be big enough.

### What you enter

- The **goal**, in dollars.
- The **current balance**, which can be zero.
- The **monthly deposit**, paid at the end of each month.
- The **assumed annual return** in percent. It may be zero, and it may even be negative.

### How the months are counted

The yearly rate is divided by 12 to get a monthly rate, called i. After m months the balance is the starting amount grown by (1 + i)^m, plus the deposits grown by ((1 + i)^m − 1) / i. If i is exactly 0, the balance is simply the starting amount plus the deposit times m. The calculator steps month by month and reports the **first month** in which the balance is at or above the goal. If your balance already meets the goal, the answer is 0.

The page then splits the months into whole years and loose months, and shows how much you paid in and how much came from interest.

### A worked case

Goal $10,000, nothing saved yet, $100 a month and a 3% return. The balance first clears the target in month 90, which is 7 years and 6 months. You will have deposited $9,000; interest adds $1,078.85, so the final balance is $10,078.85.

### Other situations worth trying

- **No return at all.** A goal of $12,000 with $200 a month takes 60 months, exactly 5 years. Starting with $2,000 shortens that to 50 months.
- **Growth without deposits.** A balance of $1,000 aiming at $2,000, with nothing added and a 6% return, needs 139 months.
- **A negative return.** With a goal of $5,000, a deposit of $50 and a return of -2%, the wait stretches to 110 months, because each month the balance loses a little before the next deposit lands.
- **Goal already met.** A $1,000 goal with $2,000 saved returns 0 months.

### Limits

The result is a mathematical projection from the numbers you type. It is not a promise of any return, and it ignores taxes, fees and inflation. Returns are treated as constant, while real markets move. Deposits are assumed to arrive at the end of each month and never to change. If the target cannot be reached within 100 years, the calculator reports an error instead of a date.
