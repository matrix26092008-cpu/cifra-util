---
tema: calc-resistencias-serie-paralelo-us
titulo: Equivalent resistance for your circuit problem
h1: Series and parallel resistor calculator for physics
titulo_seo: Series and Parallel Resistor Calculator: Req in Ohms
descripcion: Find the equivalent resistance of two to six resistors wired in series or in parallel, then use it with Ohm's law to finish your circuit problem.
entradilla: Enter the ohm values once and see what happens when the same parts are wired end to end or side by side.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### Start by looking at the wiring

Resistors are in **series** when the current has only one path through them, one after another. Then R_eq = R1 + R2 + … + Rn.

They are in **parallel** when both ends of each resistor connect to the same two points, so each branch sees the same voltage. Then 1/R_eq = 1/R1 + 1/R2 + … + 1/Rn.

### Worked case

Wire 12 Ω, 4 Ω and 6 Ω in parallel. The reciprocals are 1/12, 3/12 and 2/12, which add to 6/12. Flip that fraction and the equivalent resistance is 2 Ω. The same three parts in series would total 22 Ω.

To continue the problem, divide the source voltage by the equivalent resistance to get the total current. In series, that current passes through every resistor. In parallel, apply Ohm's law branch by branch with the full source voltage, and check that the branch currents add back up to the total. Power for any element follows from P = V·I.

### Patterns that catch errors

- Adding a resistor in series always raises the total.
- Adding one in parallel always lowers it, even if the new part is huge. Pair 1,000,000,000 Ω with 1 Ω and the parallel answer is still essentially 1 Ω.
- Four identical 10 Ω resistors in parallel give 2.5 Ω, a quarter of one of them.
- A large gap in size means the small one dominates a parallel pair: 4.7 Ω with 1,000 Ω comes to about 4.68 Ω.

### What it does not cover

Each calculation treats one group of two to six resistors, all in the same arrangement. For a combination circuit, reduce the innermost group first, write down its value, and feed that number back in with the next part. Zero-ohm entries are not accepted, so a short circuit cannot be modeled here.

The values are assumed ideal. Real components carry a tolerance, wires add a little resistance and heating changes readings, so expect your multimeter to differ slightly from the number on screen.
