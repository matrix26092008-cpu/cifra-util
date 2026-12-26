---
tema: calc-efecto-joule-en-gb
titulo: Working out the energy a resistor transfers by heating
h1: Resistor heating energy calculator: power and energy transferred
titulo_seo: Resistor Heating Energy Calculator: Power and Energy
descripcion: GCSE-style calculator for the power of a resistor and the energy it transfers by heating, using current or potential difference, with a 230 V worked case.
entradilla: Choose whether you know the current or the potential difference, add the resistance and the time, and read off the power and the energy transferred.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Exam questions on this topic usually come in two steps: find the power, then multiply by time. The calculator follows that order, so you can check each line of your own working rather than only the final answer.

### Step one: power

Power is potential difference times current. For a resistor this can be rewritten as **P = I²R**, or as **P = V²/R** if the current is not given. Pick the version that matches your data and you avoid an extra rearrangement.

### Step two: energy transferred

Energy transferred is **Q = P × t**. Time must be in seconds. A question that quotes 2 minutes needs 120 s before you substitute, and forgetting this is an easy way to lose a mark.

### A case on 230 volts

Take a resistance of 52.9 Ω with 230 V across it for 60 seconds:

- the power comes to 1,000 W, that is, one kilowatt;
- the current is 4.35 A;
- the energy transferred is 60,000 J, or 60 kJ;
- the same energy shown in kilowatt-hours is 0.02 kWh.

It is worth checking the current against the other formula: squaring the current and multiplying by the resistance should lead back to about 1,000 W. Any small mismatch comes from rounding 4.35.

### A smaller circuit

With 10 Ω and a current of 2 A for 60 s, the power is only 40 W and the energy is 2,400 J. The potential difference across the resistor works out at 20 V, which the results show too.

### Where the model stops

The resistance is treated as a constant. In a real component it can change with temperature, so the figure for a hot element may differ from what the formula predicts with its cold value.

The result is the energy transferred by the resistor, not a temperature. Turning it into a temperature rise would need the mass and specific heat capacity of whatever is being warmed, plus some account of losses to the surroundings.

For a mains supply, use the effective value of the potential difference and assume a purely resistive load. Nothing here prices the electricity or judges whether a resistor is rated to cope with the power shown, so check the component's own data before building anything.
