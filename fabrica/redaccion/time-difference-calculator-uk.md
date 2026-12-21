---
tema: calc-diferencia-horaria-gb
titulo: Work out the time elsewhere from a time in the UK
h1: Time Difference Calculator for the UK
titulo_seo: Time Difference Calculator UK: From London to Any City
descripcion: See what the time is in another city when it is a given time in the UK, with the gap in hours, summer time, date changes and the IANA database applied.
entradilla: Choose a city, a date and a time, and the calculator gives the local time there, the difference from the UK and whether it falls on the previous or next day.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

If you are in Britain and need to ring family in Sydney, join a meeting in New York or book a call with India, the gap is rarely the same all year. Both ends change their clocks on different weekends, and the UK changes twice a year. This calculator fixes one date and time and tells you exactly what it is on the other side.

### What it asks for

A **starting city**, a **destination city**, a **date** and a **time**. The answer covers the local time at the destination, the difference in hours, the relative day (same, earlier or later) and a warning if the time you entered happens twice or is skipped.

### How it works

Each place has an offset from UTC for the date and time chosen, supplied by the IANA database. Destination time is origin time, minus the origin offset, plus the destination offset; the difference is destination offset minus origin offset. All offsets are counted in minutes.

Under section 1 of the Summer Time Act 1972, time in Great Britain during summer time is one hour ahead of Greenwich mean time. That period starts at one o'clock GMT in the morning of the last Sunday in March and ends at one o'clock GMT in the morning of the last Sunday in October.

### Worked examples

- **London to New York in mid-January, 12:00**: offsets of 0 and −300 minutes, so a difference of −5 hours and 07:00 there.
- **Late October, 12:00**: the UK has gone back but New York has not yet, so the difference falls to −4 hours and it is 08:00 in New York.
- **London to Paris in July**: the gap is 1 hour, and noon in London is one in the afternoon in Paris.
- **London to Lisbon in July**: 0 hours; both are on the same summer clock.
- **London to Sydney, mid-January, ten at night**: 11 hours ahead, which is 09:00 on the next date.
- **London to Kolkata in January**: 5.5 hours, a half-hour zone.

### The repeated hour

On the last Sunday of October, half past one happens twice in London. Asking for London to Paris at that time returns a gap of 1 hour but flags it as ambiguous, because the clock shows that time on both passes.

### Limits

- The calculator relies on the rules in the IANA database, so check any place that has recently changed its rules.
- A clock time skipped in spring has no exact match.
- For tickets, legal deadlines or broadcasts, confirm the time with the organiser.
