---
tema: calc-resolver-triangulo-us
titulo: SSS, SAS, ASA and SSA: solving any triangle
h1: Triangle Solver Calculator: Sides, Angles, Area and Perimeter
titulo_seo: Triangle Solver Calculator: Find Sides, Angles and Area
descripcion: Solve right and oblique triangles with the Law of Sines, the Law of Cosines and trig ratios. Enter what you know to get sides, angles, area and perimeter.
entradilla: Pick the combination of sides and angles you already have, and get the rest of the triangle, including a second answer when one exists.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-22
---

Geometry class usually sorts triangle problems by a short code that says which parts are given. Once you spot the code, the method follows almost automatically. Throughout, side a sits across from angle A, side b across from B, and side c across from C.

### Match your givens to a method

- **SSS** (three sides): rearrange the Law of Cosines to find each angle.
- **SAS** (two sides and the angle between them): use c² = a² + b² − 2ab·cos C for the missing side.
- **ASA** or AAS (two angles and a side): get the third angle, then apply the Law of Sines, a/sin A = b/sin B = c/sin C.
- **SSA** (two sides and an angle not between them): the Law of Sines again, with a catch.
- **Right triangles**: sine, cosine, tangent and the Pythagorean theorem are enough.

### Worked SAS problem

Suppose a = 5, b = 8 and C = 60°. The Law of Cosines gives c = 7.00, so the perimeter is 20.00. Area comes from ½·a·b·sin C and equals **17.32** square units. If your measurements are in feet, that is square feet; the tool does not convert units for you.

### The SSA catch

Take a = 6, b = 8 and A = 30°. Two different triangles satisfy those facts. One has side c = 11.40 and an area of 22.80. The other has an obtuse angle B of 138.19°, a much shorter side c of 2.46 and an area of just 4.91. Both are correct, so reread the problem or check your sketch to see which one it means.

Now try a = 10 and b = 5 with the same angle A. Only one triangle works: B = 14.48°, c = 14.01, area 17.52.

### Quick sanity checks

The longest side should face the largest angle. Any two sides added together must beat the third one. If an answer breaks either rule, look for a side typed into the wrong box.

### Limits worth knowing

This solver handles flat triangles only, not spherical ones used in long-distance navigation. Angles go in as degrees, never radians. Displayed values are rounded to two decimals, which can leave a tiny mismatch if you feed them back into another formula. It also gives answers without the written steps a teacher may ask for, so copy the law you used into your work. For framing, roofing or land layout, treat the numbers as a check: a tape that sags or an angle read slightly off will matter more than any rounding.
