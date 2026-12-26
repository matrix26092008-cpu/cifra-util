---
tema: calc-constante-equilibrio-uk
titulo: Calculating Kc and testing a mixture with Q
h1: Kc calculator: equilibrium constant and reaction quotient
titulo_seo: Kc calculator for equilibrium constants and Q values
descripcion: Calculate Kc from equilibrium concentrations, or find the reaction quotient Q and see which way a mixture will shift, using balanced-equation coefficients.
entradilla: Enter up to two reactants and two products to build the expression and evaluate it.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

For a reversible reaction written aA + bB ⇌ cC + dD, the equilibrium constant in terms of concentration is:

**Kc = [C]^c[D]^d / ([A]^a[B]^b)**

Square brackets mean concentration in mol per cubic decimetre, measured once the system has settled.

### Example with unequal moles

Take A + 3B ⇌ 2C, with equilibrium concentrations of 1 for A, 2 for B and 4 for C. The top line is 4 squared, which is 16. The bottom line is 1 multiplied by 2 cubed, which is 8. So **Kc = 2.00**.

The coefficients on the right total two fewer than those on the left, a change of -2. That leftover sets the units: here Kc is expressed in dm⁶ mol⁻². When the two sides balance in number, the units cancel completely.

### Testing a mixture that has not settled

The quotient Q uses the same expression with whatever concentrations are present at that moment. Compare it with the known constant.

| Comparison | What happens |
|---|---|
| Q below Kc | position moves towards products |
| Q above Kc | position moves towards reactants |
| Q equal to Kc | already at equilibrium |

For A ⇌ C with 0.1 of A, 0.5 of C and Kc = 2, the quotient is 5.00. It overshoots the constant, so some C converts back into A.

For A + B ⇌ C with only reactants present, Q is zero, and the reaction can only go forwards at first.

### Common slips

Using moles instead of concentrations is the usual error when the volume is not 1 dm³. Divide each amount by the volume first. Also check that you have equilibrium values, not starting ones; an ICE-style table gets you from one to the other, and the calculator does not build it for you.

### What it assumes

The equation must already be balanced, and every species entered should be in the same phase. Pure solids are left out of the expression, so give them a coefficient of zero. The constant changes with temperature but not with starting amounts or a catalyst, so use a value that matches the conditions in your question. Kc describes how far a reaction goes, never how quickly it gets there.
