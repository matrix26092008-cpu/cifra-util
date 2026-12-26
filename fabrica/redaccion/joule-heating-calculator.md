---
tema: calc-efecto-joule-en-us
titulo: From current and resistance to joules of heat
h1: Joule heating calculator: resistor power and heat over time
titulo_seo: Joule Heating Calculator: Resistor Power and Heat Output
descripcion: Find the power a resistor dissipates and the heat it releases in a chosen time, from current or voltage, with a worked 6-ohm example and clear limits.
entradilla: Enter a resistance, either the current or the voltage, and a time in seconds. You get watts first, then the heat in joules, kilojoules and kWh.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

A resistor carrying current turns electrical energy into thermal energy. How fast it does so is the power, P, and how much piles up after a while is the heat, Q.

### Two routes to the same power

Which formula to use depends on what you measured:

- If you know the current, use **P = I²·R**.
- If you know the voltage across the resistor, use **P = V²/R**.

Both describe one component, so they agree whenever V, I and R are consistent with each other. After that, **Q = P·t**, with t in seconds and Q in joules.

Notice the square. Doubling the current through a fixed resistance does not double the heat rate; it multiplies it by 4. The same applies to voltage in the second form.

### Worked example: 6 ohms on 12 volts

Suppose a 6 Ω resistor sits across 12 V for 300 seconds, which is 5 minutes.

1. Power: 12 squared divided by 6 gives 24 W.
2. Heat: 24 W for 300 s gives 7,200 J, or 7.20 kJ.
3. Current drawn: 2 A.

In kilowatt-hours the display reads 0.00. That is not an error: the amount is simply too small to show with two decimals. A longer run makes the unit more readable. For instance, 100 Ω carrying 0.5 A for 3,600 seconds releases 90,000 J, which appears as 0.03 kWh.

### Zero cases

With a time of zero, a 5 Ω resistor at 3 A still has a power of 45 W, yet no heat has been delivered. With zero current, both power and heat vanish no matter how long you wait.

### What the numbers leave out

The calculation holds the resistance fixed. Real conductors can change resistance as they warm up, so a long run at high power may drift away from the simple product.

It also treats all the energy as released by the resistor and says nothing about where that heat goes next. You will not get a final temperature, a cooling rate or a safe wattage rating from these inputs, since mass, material and airflow are not among them.

For alternating current, the values to enter are the effective (rms) ones, and the load should behave as a pure resistance. Motors and capacitive circuits need a fuller analysis than this page offers.
