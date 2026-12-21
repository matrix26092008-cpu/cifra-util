---
tema: calc-diferencia-horaria-us
titulo: What time is it there when it is this time here
h1: Time Difference Calculator Between Cities
titulo_seo: Time Difference Calculator Between Cities and Time Zones
descripcion: Find the local time in another city and the hours between two places, with daylight saving time, date changes and the IANA time zone database built in.
entradilla: Pick a starting city, a destination, a date and a time, and see the local time there, the difference in hours and whether the date shifts.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Scheduling a call between Phoenix and Denver sounds easy until the calendar turns and the answer changes. This calculator works out the time in a second city for one specific date and time, so you do not have to guess which side of a clock change you are on.

### What you enter

Four things: a **starting city**, a **destination city**, a **date** and a **time** at the start. You get the destination's local time, the difference in hours, whether the date moves forward or back, and a flag if the time you typed happens twice or not at all.

### How the math works

Every zone has an offset from UTC that depends on the date and time, taken from the IANA Time Zone Database. Destination time equals origin time, minus the origin offset, plus the destination offset. The difference is simply the destination offset minus the origin offset. Offsets are held in minutes, which is why half-hour zones come out right.

For the United States, NIST states that daylight saving time begins at 2:00 a.m. on the second Sunday of March and ends at 2:00 a.m. on the first Sunday of November. Hawaii, American Samoa, Guam, Puerto Rico, the Virgin Islands and most of Arizona do not observe it.

### Worked examples

- **New York to London in mid-winter, 09:00**: the offsets are −300 and 0 minutes, so London is 5 hours ahead and it is two in the afternoon there.
- **Same pair, later in March**: New York has already moved its clocks and London has not, so the gap shrinks to 4 hours.
- **New York to Tokyo, midsummer, 12:00**: 13 hours ahead, which lands at 01:00 on the next date.
- **Phoenix to Denver**: in July the difference is 1 hour; in January it is 0, because Phoenix stays put while Denver moves its clocks.
- **New York to Kolkata, midsummer, 12:00**: 9.5 hours, a half-hour zone.

### The hour that happens twice

When clocks go back in November, one local hour repeats. Take half past one in the morning in New York on that first Sunday: the calculator reports a 4-hour gap to London but marks the answer as ambiguous, since the time could mean either pass of the clock.

### Limits

- Results follow the rules stored in the database; if a place changes its rules, double-check.
- A time skipped when clocks spring forward has no exact equivalent.
- For flights, contracts or anything official, confirm the schedule with the organizer.
