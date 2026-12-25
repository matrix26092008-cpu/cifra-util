---
tema: calc-conversor-caudal-en-us
titulo: Moving between GPM, CFM and liters per second
h1: Flow Rate Converter: GPM, CFM and Liters per Second
titulo_seo: Flow Rate Converter for GPM, CFM and Liters per Second
descripcion: Convert flow rates among US and imperial GPM, CFM, liters per second or minute and cubic meters, with the formula and a worked example you can check.
entradilla: Pump curves speak in gallons per minute, fan schedules in cubic feet per minute, and metric data sheets in liters. This converter puts them on one scale.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

A flow rate says how much volume passes a point in a given time. Because both the volume unit and the time unit can change, mental shortcuts go wrong easily, especially when a metric spec sheet lands next to a US pump label.

### The method behind the result

Every unit is first expressed as a number of cubic meters per second. The converter then divides:

**Result = value × (m³/s of the source unit) ÷ (m³/s of the target unit)**

The factors for gallons, cubic feet per minute and liters come from the NIST guide to the SI. Using a single base unit means that going from CFM to GPM follows exactly the same steps as going from L/min to m³/h.

### A worked example

Say a circulator is rated at 36 m³/h and your system drawing is in liters per second. Enter 36, choose cubic meters per hour as the source and L/s as the target. The answer is 10.00 L/s, which is also 600.00 L/min, or 0.01 m³/s.

For a feel of the US units, 1 gallon per minute equals 3.79 L/min, or 0.06 L/s. One cubic foot per minute is a noticeably bigger stream: 0.47 L/s, the same as 7.48 US gpm.

### Watch which gallon you mean

The imperial gallon is larger than the US one. One imperial gpm works out to 4.55 L/min, which is 1.20 US gpm. Equipment built for British or older Canadian markets may use it, so check the nameplate before comparing figures.

### What the converter does not do

- It converts volume per time only. Mass flow, such as pounds per hour, needs the density of the fluid.
- It does not correct gas volumes for temperature or pressure, so actual CFM and standard CFM are not translated into one another.
- It says nothing about pipe size, velocity or head loss. A converted number is the same flow under a different label, not a sizing calculation.

Negative or very large entries are a sign to recheck the source value. A zero simply returns zero in every unit.
