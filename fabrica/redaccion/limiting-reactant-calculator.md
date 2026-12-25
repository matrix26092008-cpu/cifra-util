---
tema: calc-reactivo-limitante-en-us
titulo: Which reactant runs out first?
h1: Limiting Reactant Calculator With Excess and Product Mass
titulo_seo: Limiting Reactant Calculator: Excess and Product Mass
descripcion: Enter coefficients, grams and molar masses for A + B → P to find the limiting reactant, how much of the other is left and the theoretical product mass.
entradilla: Fill in both reactants of a balanced equation and see which one caps the reaction, what remains and how much product can form.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-25
---

Recipes fail when one ingredient is gone, no matter how much of the others you have. Chemical reactions work the same way, and the ingredient that gives out is the limiting reactant.

### Set up the problem

You need a balanced equation of the form a A + b B → p P. For each reactant, type its coefficient, its mass in grams and its molar mass. For the product, type the coefficient and molar mass.

### A case where grams mislead

Take A + 3 B → 2 C. You start with about 28.01 g of A (molar mass 28.01 g/mol) and 10 g of B (2.02 g/mol), and C has a molar mass of 17.03 g/mol.

- A amounts to exactly 1.00 mol.
- B amounts to about 4.96 mol, but the equation needs three for every one of A.
- A therefore finishes first and **is the limiting reactant**.

The theoretical yield is 34.06 g of C. Only 6.05 g of B gets used, leaving 3.95 g unreacted.

### How the decision is made

The tool turns each mass into moles and divides by the coefficient. Whichever quotient is smaller sets the extent of reaction. Product and leftovers are then computed from that single number:

product = extent · p · Mp

excess = mass − extent · coefficient · M

### Another quick check

For 2 A + B → 2 C with roughly 4.6 g of A (22.99 g/mol) and 14.18 g of B (70.9 g/mol), A limits the reaction, 11.69 g of C can form and 7.09 g of B stays behind.

### Common slips

Comparing grams directly is the classic error. Forgetting to divide by the coefficients is the next one. An unbalanced equation also ruins the answer, and the calculator will not catch it for you.

### Theory versus the bench

The mass shown is an upper bound. Impure starting materials, side reactions, incomplete conversion and losses during filtering usually leave you with less. Dividing what you actually collected by this figure gives your percent yield. On a lab report, record the molar masses you used, since small differences in them shift the last decimal and can explain why your number and a classmate's do not quite agree.
