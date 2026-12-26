---
tema: calc-temperatura-equilibrio-mezcla-us
titulo: Finding the final temperature from a heat balance
h1: Equilibrium temperature calculator for two objects or liquids
titulo_seo: Equilibrium Temperature Calculator: Mixing Two Objects
descripcion: Find the final temperature when two objects or liquids reach thermal equilibrium. Enter mass, specific heat and starting temperature for each one.
entradilla: Enter the mass, specific heat and starting temperature of two bodies to see where they settle and how much heat moves between them.
periodo_datos: no_aplica
redactado_por: IA
fecha: 2026-12-26
---

Put a warm object in contact with a cool one and thermal energy moves from the first to the second until both share one temperature. If nothing escapes to the surroundings, the heat released on one side equals the heat absorbed on the other, and that balance is all you need.

### From Q = mc∆T to the final temperature

Write Q = mc∆T for each body, set the two amounts equal with opposite signs, and solve for Tf:

**Tf = (m1·c1·T1 + m2·c2·T2) / (m1·c1 + m2·c2)**

The result is a weighted average. Each starting temperature counts in proportion to the product m·c, the heat capacity of that body, so mass alone does not decide the outcome.

### A worked problem

Body 1 has a mass of 1 kg, a specific heat of 4,000 J/(kg·°C) and starts at 80 °C. Body 2 has a mass of 2 kg, a specific heat of 1,000 J/(kg·°C) and starts at 20 °C.

1. Heat capacities: 4,000 J/°C for the first and 2,000 J/°C for the second.
2. Weighted average: the final temperature is **60 °C**.
3. Heat transferred: 80 kJ leaves body 1 and enters body 2.

Body 1 drops by 20 degrees while body 2 climbs by 40. The lighter one changes less here because its heat capacity is larger.

### Quick ways to check an answer

- Equal masses of the same substance meet halfway: 1 kg at 90 °C with 1 kg at 10 °C ends at 50 °C.
- The final value always lies between the two starting temperatures. If yours does not, look for a sign error.
- Two bodies that both start at 30 °C stay at 30 °C, and no heat is exchanged.
- A small, hot object barely warms a large bath. With 0.5 kg at 200 °C and 2 kg at 15 °C, using 400 and 4,000 J/(kg·°C), the mixture settles at 19.51 °C.

### What the model leaves out

The calculation treats the pair as isolated. A real container, the air and a thermometer also take or give some heat, so a lab reading can differ. It also assumes that each specific heat stays constant and that neither body melts, freezes or boils on the way, since a change of phase needs an extra energy term. The specific heats shown at first are exercise numbers, not those of real substances: replace them with the values from your problem or table.
