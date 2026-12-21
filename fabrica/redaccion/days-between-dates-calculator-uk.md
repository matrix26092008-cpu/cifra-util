---
tema: calc-dias-entre-fechas-gb
titulo: Counting days between two dates, or adding days to a date
h1: Days Between Dates Calculator: Count or Add Calendar Days
titulo_seo: Days Between Dates Calculator for Deadlines and Gaps
descripcion: Count the calendar days between two dates, or add or subtract days to find a due date. Start day excluded by default, with weeks and weekday shown.
entradilla: Pick two dates to see how many calendar days lie between them, or pick one date and a number of days to find the date that results. Weekends and bank holidays are included.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.5)
fecha: 2026-12-21
---

Deadlines are usually written as "within 14 days" or "no later than 30 days after". This calculator works through both versions of that question. In **between** mode you give a start and an end date and it returns the gap in days. In **add** mode you give a start date and a number of days, positive or negative, and it returns the resulting date.

### The counting rule

The page counts **calendar days**, so weekends and bank holidays are included. By default the first day is left out. That follows the approach of the Civil Procedure Rules for England and Wales, which treat a period stated in days as running from the day after the one on which it begins. If you tick the option to include the start day, the answer goes up by 1.

In symbols: days between = end date − start date, and due date = start date + N days.

### Worked examples

Between the first and the last day of March 2026, the answer is **30 days**. Count the start day as well and it becomes **31**. The result also appears as weeks and leftover days: 4 weeks and 3 days in the second case.

A date set against itself shows how the option behaves. From any day to that same day, the gap is **0**, and with the start day included it is **1**.

Adding works the same way. Take 16 December 2026 and add 30 days: the due date is **15 January 2027**, which is 4 weeks and 2 days later. Start from 2 October 2023 and add 14 days, and you land on 16 October, exactly 2 weeks and 0 days on.

### Leap years and month ends

The tool follows the real calendar. From the first of January in 2024 to the same date a year on gives **366** days, a leap year. The same span starting in 2023 gives **365**. Century years follow the full Gregorian rule too, so a century year is not automatically treated as a leap year. Adding 30 days to 31 January 2025 lands on 2 March, since February is short.

### Direction

If the end date comes before the start date, the page still reports the size of the gap, and flags that it runs backwards. Ten March to the first of March in 2025 reads as **9** days.

### What it does not do

- **No working-day counts.** Weekends and bank holidays are never skipped.
- **No legal advice.** Court, tribunal and contract deadlines can have their own rules about how days are counted. Check the rule that applies to you before relying on the date.
- **No time of day.** Only whole dates are compared.
