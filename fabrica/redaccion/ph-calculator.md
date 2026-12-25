---
tema: calc-ph-us
titulo: Reading acidity on a logarithmic scale
h1: pH calculator: from hydrogen ion concentration and back
titulo_seo: pH calculator with pOH and hydrogen ion concentration
descripcion: Turn hydrogen ion concentration into pH and pOH, or go from pH back to mol/L. Worked chemistry examples, the role of pKw and limits for strong solutions.
entradilla: Type a concentration to get the pH, or a pH to get the concentration, with pOH shown alongside.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

The concentration of hydrogen ions in water solutions spans many powers of ten. Taking a logarithm squeezes that range into numbers you can compare at a glance.

### Definitions
**pH = −log10[H3O+]** and, going back, **[H3O+] = 10^(−pH)** in mol/L. The companion value is pOH = pKw − pH. At room temperature pKw is usually taken as 14.

A lower pH means more acidic. Each whole step is a tenfold change in concentration, so a solution at pH 2 holds ten times more hydrogen ions than one at pH 3.

### Examples
- One thousandth of a mole per liter gives pH 3.00 and pOH 11.00.
- 2 × 10 to the −5 mol/L gives pH 4.70, pOH 9.30.
- 0.5 mol/L gives 0.30, with pOH 13.70.
- A pH of 2 corresponds to 0.01 mol/L.

### Below zero is possible
The scale is often drawn from 0 to 14, but the formula has no such fence. A pH of 0 means 1.00 mol/L with pOH 14.00, and a pH of -1 means 10.00 mol/L with pOH 15.00.

### When temperature changes
The ion product of water depends on temperature, so you can override pKw. With 0.25 mol/L and pKw set to 13.99, the pH is 0.60 and the pOH 13.39.

### What this does not cover
Your input is the concentration of hydronium itself. For a strong acid that gives up all its protons you can often use the acid's concentration, but a weak acid only partly ionizes and needs an equilibrium calculation with Ka first.

In concentrated solutions, activity differs from concentration, so a pH meter will not match the arithmetic exactly. Extremely dilute acids are a second trap: the hydrogen ions from water itself then matter, and the simple formula can suggest a basic pH for an acid, which is impossible.

Report as many decimals in pH as you have significant figures in the concentration.
