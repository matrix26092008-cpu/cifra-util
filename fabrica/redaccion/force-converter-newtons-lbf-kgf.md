---
tema: calc-conversor-fuerza-en-us
titulo: Pounds-force, kilograms-force and newtons without mix-ups
h1: Force converter: newtons, lbf, kgf, kilonewtons and dynes
titulo_seo: Force converter: newtons to lbf, kgf, kilonewtons, dynes
descripcion: Convert force between newtons, pound-force, kilogram-force, kilonewtons and dynes using exact NIST factors, with worked examples and common pitfalls.
entradilla: Pick the unit you have and the unit you want. Every conversion passes through the newton, so the factors stay consistent.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

In everyday US speech "pound" covers both how much stuff there is and how hard it pushes down. Engineering keeps those apart, which is why the unit here is written lbf, for pound-force.

### One hub, five units
The calculator turns your figure into newtons first, then into the target unit:

- 1 kilonewton is 1,000 newtons.
- 1 kilogram-force is the pull of standard gravity on one kilogram.
- 1 pound-force is that same standard gravity acting on one pound of mass.
- 1 dyne is a very small unit, ten to the minus 5 newtons.

The rule is simple: result = value × (newtons in the starting unit) ÷ (newtons in the ending unit).

### Worked examples
Enter 1 lbf and ask for newtons: the answer is 4.45 N, or about 0.45 kgf. Enter 100 N and ask for kilogram-force: you get 10.20 kgf, which is also 22.48 lbf.

For structural-size numbers, 1 kN equals 224.81 lbf or 101.97 kgf. Going the small way, 500,000 dynes make just 5.00 N.

A 10 kgf load reads 98.07 N and 22.05 lbf. If a gym plate or luggage scale says kilograms, this is the conversion you want when a spec sheet asks for force.

### Traps worth avoiding
**Mass is not force.** A kilogram-force equals the weight of a kilogram only under standard gravity. On the Moon the mass is unchanged while the weight is far lower, and this converter does not adjust for location.

**Pound-force is not the poundal** or the slug. The slug measures mass, and neither unit is offered here.

**Torque looks similar but differs.** A pound-foot is a force multiplied by a distance; converting it as if it were lbf gives nonsense.

**Rounding.** Results show two decimals, so very small forces can display as 0.00 in a large unit even though they are not zero. Switch to a smaller unit, such as dynes, to see them. A true zero input stays 0.00 everywhere.

For load ratings on lifting gear or fasteners, use the figure printed by the manufacturer and its safety factor. A unit conversion tells you nothing about whether a part can carry the load.
