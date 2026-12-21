---
tema: calc-edad-exacta-gb
titulo: Working out an exact age in years, months and days
h1: Age Calculator: Exact Age in Years, Months and Days
titulo_seo: Age Calculator: Exact Age in Years, Months and Days
descripcion: Enter a date of birth and a reference date to see exact age in years, months and days, the total days lived and the days left until the next birthday.
entradilla: Give a date of birth and the date you want to measure to, and the calculator returns the age broken down into years, months and days, plus the total number of days.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.5)
fecha: 2026-12-21
---

"How old are you?" usually gets a single number. Forms, school entry rules and plain curiosity sometimes need more: exactly how many years, months and days have passed since birth. This page takes a **date of birth** and a **reference date**, which is today unless you change it, and breaks the gap into those three parts. It also gives the **total days** and the **days remaining until the next birthday**.

### How the age is built

The calculation works date to date, in three steps:

1. **Years**: the number of completed birthdays up to the reference date.
2. **Months**: the completed months that have passed since the last birthday.
3. **Days**: whatever calendar days remain after that.

When the target month has no matching day, the last day of that month is used. That matters for births at the end of a month, and for people born on 29 February.

In England and Wales the Family Law Reform Act 1969 says that a person reaches a given age at the start of the relevant anniversary of the birth date. The calculator's year count matches that idea: the new year of age begins when the anniversary day begins.

### A worked example

Someone born on 1 January 2000, measured on 16 December 2026, is **26 years, 11 months and 15 days** old. In total, 9,846 days have passed, and the next birthday is **16 days** away.

A second case: born on 15 June and measured on the same reference date, with a birth year 41 years earlier, the result is 41 years, 6 months and 1 day, which is 15,159 days.

### Edge cases the tool handles

- **Leap-day births.** Born on 29 February 2000 and measured on 29 February 2004, the age is exactly **4 years**, 0 months and 0 days, or 1,461 days.
- **End-of-month births.** From the last day of January to the last day of March in 2026 comes out as 2 months and no days, which is 59 days in total.
- **Babies under a year.** A baby who is a single day short of a first birthday on 16 December 2026 shows an age of 0 years, 11 months and 29 days. The day count is 364.
- **Born today.** Everything is zero, and the next birthday is 365 days away.

### Limits

- The result is a calendar count, not a legal ruling. Entitlements and age limits can depend on rules outside this page.
- Only dates are compared; the hour of birth and time zones play no part.
- A reference date earlier than the birth date is not a valid input.
