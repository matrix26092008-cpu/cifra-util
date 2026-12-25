---
tema: calc-conversor-tiempo-en-us
titulo: Turn raw seconds into hours, days or weeks
h1: Time Converter: Seconds, Minutes, Hours, Days and Weeks
titulo_seo: Time Converter: Seconds to Hours, Days, Weeks and Years
descripcion: Convert any duration between seconds, minutes, hours, days, weeks and 365-day years. See how the factors work and check examples such as 100,000 seconds.
entradilla: Pick a starting unit and a target unit to translate a duration without doing the chain of multiplications yourself.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

A log file says a job ran for 100,000 seconds. Is that an afternoon or more than a day? Converting gives 27.78 hours, which is 1.16 days, or 1,666.67 minutes.

### One common yardstick

The converter first turns your value into seconds, then divides by the size of the target unit.

- 1 minute = 60 seconds
- 1 hour = 3,600 seconds
- 1 day = 86,400 seconds
- 1 week = 7 days
- 1 year = 365 days

In short: **result = value × factor(from) ÷ factor(to)**.

### Project planning example

Three weeks sounds modest, yet it holds 21 days, 504 hours, 30,240 minutes or 1,814,400 seconds. Those figures are calendar time. A work schedule with evenings and weekends off contains far fewer working hours, so do not use this total to estimate billable time.

### Decimal hours are not minutes

This trips up many people filling out timesheets. Ninety minutes comes out as 1.50 hours, meaning one and a half hours, and the digits after the point are not a count of minutes. To read a decimal, multiply the part after the point by 60. The same 90 minutes is 5,400 seconds, or about 0.06 day.

### Signed values

Negative inputs are allowed and keep their sign, which helps with offsets and countdowns. For instance, −2 hours becomes −120 minutes.

### About the year

Here a year always means 365 days: 8,760 hours, or about 52.14 weeks. Leap days are left out, and there is no month unit because months differ in length. To count the days between two actual dates, use a calendar-based tool.

The converter also ignores time zones and daylight saving changes. It measures how long something lasts, not what the clock on the wall will read when it ends. Very large results are rounded to two decimals, and a tiny value expressed in a big unit can show as 0.00.
