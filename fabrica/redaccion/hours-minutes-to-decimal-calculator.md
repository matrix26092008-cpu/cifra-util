---
tema: calc-horas-minutos-decimal-us
titulo: Turning hours and minutes into decimal hours for timesheets
h1: Hours and Minutes to Decimal Hours Calculator
titulo_seo: Hours and Minutes to Decimal Hours Calculator Online
descripcion: Convert hours and minutes to decimal hours for timesheets and invoices, or turn decimal hours back into hours, minutes and seconds, with the math shown.
entradilla: Enter hours and minutes to get a decimal figure, or enter a decimal figure to see it as hours, minutes and seconds. Total seconds are shown too.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

A timesheet that says 2 hours 20 minutes does not multiply neatly by an hourly rate, because minutes run to 60 while decimals count in tenths and hundredths. The fix is to express the minutes as a fraction of an hour. This calculator does that in both directions, and it also gives the total in seconds so you can see exactly what was converted.

### Hours and minutes to decimal

Divide the minutes by 60 and add the result to the hours. So 20 minutes is a third of an hour, shown as 0.33 once rounded to two decimals.

Some more cases the tool returns:

- 1 hour 30 minutes is 1.50 hours, which is 90 minutes or 5,400 seconds.
- 2 hours 20 minutes is 2.33 hours, or 140 minutes and 8,400 seconds.
- 8 hours 15 minutes is 8.25 hours, or 495 minutes and 29,700 seconds.
- 0 hours 0 minutes is 0.00.

The page treats a clock reading and a rounded decimal as different things. Because 2.33 is a rounded version of two and a third hours, converting it back does not return exactly 20 minutes.

### Decimal to hours, minutes and seconds

The reverse path multiplies the decimal by 3,600 to get total seconds, rounds to a whole second, then splits the total. Hours are the whole number of 3,600-second blocks, minutes are the whole number of 60-second blocks in what is left, and seconds are the remainder.

- 1.5 hours returns 1 hour 30 minutes.
- 7.75 hours returns 7 hours 45 minutes, which is 465 minutes.
- 2.33 hours returns 2 hours 19 minutes 48 seconds, which is 139.80 minutes.
- 0.01 hours returns 36 seconds, which is 0.60 minutes.

### Large totals

For a very long running total, such as 9,999 hours 59 minutes, the calculator gives 9,999.98 decimal hours, 599,999 minutes and 35,999,940 seconds.

### Things to keep in mind

- The reference relationship is 1 hour equals 60 minutes equals 3,600 seconds. The NIST guide to the SI lists the minute and the hour as non-SI units accepted for use with the SI.
- Two decimal places are shown, so a result like 0.33 is an approximation. If you bill by the minute, keep the minute total instead.
- The tool converts durations only. It does not subtract break times, add overtime or apply pay rules.
