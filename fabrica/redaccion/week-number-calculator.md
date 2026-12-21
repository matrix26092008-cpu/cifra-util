---
tema: calc-semana-del-anio-us
titulo: Week numbers, the ISO way: Monday to Sunday
h1: Week Number Calculator: ISO 8601 Week for Any Date
titulo_seo: Week Number Calculator: ISO Week of Any Date Online
descripcion: See which ISO 8601 week a date falls in, the ISO year and the weekday, or turn a year and week number back into its Monday-to-Sunday date range.
entradilla: Look up the week number of a date, or enter a year and week to see when that week starts and ends. The count follows the ISO 8601 rule.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Calendars in the United States often show weeks starting on Sunday, yet payroll schedules, shipping documents and project plans frequently refer to "week 5" or "week 12". For those numbers, ISO 8601 supplies a single definition, and this page applies it.

### The two lookups

**From a date.** Enter any date and you get its week number, the ISO year that week belongs to, the weekday from 1 (Monday) to 7 (Sunday) and how many weeks that ISO year contains.

**From a week.** Enter a year and a week number and you get the first and last day of that week.

### The rule

NIST reproduces the ISO 8601:1988 wording in Federal Information Processing Standards Publication 4-1, issued in 1991. A calendar week is a seven-day period starting on Monday, and the first calendar week of the year is the one that includes the first Thursday of that year. Put differently, that is the week holding January 4.

### How the calculation runs

1. Move the date to the Thursday of its own week: add 4 days, then subtract the weekday number.
2. The year of that Thursday is the ISO year. This can differ from the year printed on the calendar day itself.
3. Take the Thursday's day-of-year, subtract 1, divide by 7, round down and add 1. That is the week number.

### Edge cases the calculator handles

- A Wednesday in mid-December 2026 is in week 51. The ISO year 2026 has 53 weeks.
- January 1, 2021 is a Friday, but it still belongs to week 53 of ISO year 2020.
- The Monday at the end of December 2024 already counts as week 1 of 2025, a year with 52 weeks.
- January 1, 2026 is a Thursday, so it sits in week 1 of 2026.
- January 3, 2027 is a Sunday that closes week 53 of 2026.
- The Sunday just before it, still in December 2024, closes week 52 of 2024.
- The leap day of 2024 lands in week 9.

### Limits

This tool does not support the system where weeks begin on Sunday and week 1 contains January 1. A week number from that system can differ from the ISO one, particularly in the first and last days of December and January. Confirm which numbering your employer, vendor or software uses before relying on a figure from here.
