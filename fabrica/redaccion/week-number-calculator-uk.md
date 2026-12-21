---
tema: calc-semana-del-anio-gb
titulo: ISO week numbers: how weeks are counted from Monday
h1: Week number calculator UK: ISO week of any date
titulo_seo: Week Number Calculator UK: ISO 8601 Week of Any Date
descripcion: Find the ISO 8601 week number of any date, or the Monday and Sunday of a given week. Weeks start on Monday and week 1 is the one with the first Thursday.
entradilla: Pick a date to see its ISO week number and week-year, or enter a year and week to get the dates it covers. Weeks run from Monday to Sunday.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic) a partir del encargo de la estación 5
fecha: 2026-12-21
---

Payroll calendars, school terms and project plans often say "week 51" without a date. Which week is that? This calculator converts in both directions: from a date to its week number, or from a year and week number to the Monday and Sunday it spans. It follows ISO 8601, the standard that UK government systems are asked to use for dates and times.

### The ISO rules

- A week starts on Monday and ends on Sunday.
- Week 1 is the week that contains the first Thursday of the year.
- A year has either 52 or 53 weeks.

In practice the calculator finds the Thursday of the week your date is in. The year of that Thursday is the ISO year, and the week number comes from counting how many whole weeks have passed since the start of that year, plus one. Days are numbered 1 for Monday to 7 for Sunday.

### Why the year can look wrong

The first days of January can belong to the last week of the previous year, and the last days of December to week 1 of the next. That is the "week year" trap that caused a bug on GOV.UK, which the Government Digital Service wrote about in 2021.

Some examples:

- **1 January 2021** was a Friday (day 5) and falls in week 53 of ISO year 2020, which has 53 weeks.
- **1 January 2026** is a Thursday (day 4), so it makes week 1 of 2026 straight away.
- **The first Sunday of January in the year after 2026** is day 7 and still belongs to week 53 of 2026, because 2026 has 53 weeks.
- **The Monday at the very end of December 2024** is day 1 and falls in week 1 of 2025, a year with 52 weeks. The Sunday just before it is in week 52 of 2024.
- **A day in late February 2024**, a Thursday, is simply in week 9 of 2024. Most dates are not tricky; only the turn of the year is.

### Going from week to dates

Switch to week mode, enter 2026 and week 53, and you get the Monday and Sunday of that week. Asking for week 53 of 2020 works because that year has one; week 1 of 2025 returns the week that starts in late December 2024.

### Limits

- ISO weeks are not the same as the week numbers in some diaries or the US system, where weeks may begin on Sunday.
- The result describes the calendar only: it does not know about bank holidays or term dates.
