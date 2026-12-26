---
tema: calc-energia-libre-gibbs-en-gb
titulo: Is the reaction feasible? Reading the sign of ΔG
h1: Gibbs free energy calculator with feasibility temperature
titulo_seo: Gibbs Free Energy Calculator: ΔG = ΔH − TΔS and T at Zero
descripcion: Find ΔG from enthalpy, entropy and temperature, see whether a reaction is feasible and get the temperature where ΔG is zero, with a worked example.
entradilla: Put in ΔH, ΔS and a temperature in kelvin to get the free energy change, its sign and the crossover temperature.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Enthalpy alone does not decide whether a change can happen. Entropy matters as well, and temperature controls how much weight it carries. The free energy expression brings the three together:

**ΔG = ΔH − TΔS**

Here ΔH is in kilojoules per mole, T in kelvin and ΔS in joules per kelvin per mole. Since the two energy units differ, the entropy term is divided by 1000 before subtracting. Forgetting that step is the classic slip in hand calculations.

### Worked example: a reaction that needs heat

Take ΔH = 178 and ΔS = 161 at 298 K. The calculator returns ΔG = **130.02 kJ/mol**. The value is positive, so the reaction is not feasible at that temperature.

Both ΔH and ΔS are positive, which means raising T makes the subtracted term grow. The crossover, found from T = 1000 × ΔH ÷ ΔS, is 1,105.59 K. Run the same data at 1200 K and ΔG becomes −15.20 kJ/mol: now feasible.

### The four sign patterns

- Negative ΔH with positive ΔS: ΔG is negative at any temperature.
- Positive ΔH with negative ΔS: ΔG never drops below zero.
- Both positive: feasible only above the crossover.
- Both negative: feasible only below it. For ΔH = −91.88 and ΔS = −198.11, ΔG is −32.81 at 298.15 K and the switch happens at 463.79 K.

### Limits to keep in mind

The method treats ΔH and ΔS as constants while the temperature changes. That is an approximation, so a crossover far from the temperature of your data deserves caution, particularly if a substance melts or boils along the way.

Feasible also does not mean fast. A negative ΔG tells you nothing about activation energy or reaction rate, and a mixture can sit unchanged for a very long time.

The result refers to the values you type. If they are standard values, the answer describes standard conditions, not whatever concentrations or pressures you have in your flask.
