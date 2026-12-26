---
tema: calc-moment-of-inertia-uk
titulo: How shape and axis change a body's moment of inertia
h1: Moment of inertia calculator: point mass, rod, disc and sphere
titulo_seo: Moment of Inertia Calculator: Rod, Disc and Sphere
descripcion: Calculate the moment of inertia of a point mass, a rod about its centre or end, a disc or a solid sphere, with the formula for each and worked Physics cases.
entradilla: Select the shape and axis, then enter the mass and the relevant length or radius. The result comes with the coefficient that multiplies m and the length squared.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Mass alone does not tell you how hard something is to spin up. What matters is how far that mass sits from the axis, and the moment of inertia packages both facts into one number, measured in kg m².

### Five cases, one pattern

Every formula here reads "coefficient × mass × distance squared":

| Body and axis | Formula | Coefficient |
|---|---|---|
| Point mass | I = mr² | 1 |
| Rod, about its centre | I = ml²/12 | 0.08 |
| Rod, about one end | I = ml²/3 | 0.33 |
| Disc, about its centre | I = mr²/2 | 0.5 |
| Solid sphere, about its centre | I = 2mr²/5 | 0.4 |

For the rods, the distance to enter is the full length l. For the other shapes it is the radius.

### A disc and a sphere

A disc of mass 2 kg and radius 0.5 m, turning about its centre, has I = 0.25 kg m². A solid sphere of 10 kg with the same radius has I = 1 kg m². The sphere is five times as massive but only four times as hard to angularly accelerate, because its coefficient is smaller than the disc's.

### Moving the axis along a rod

A rod of 12 kg and length 2 m about its midpoint gives 4 kg m². Pivot a 6 kg rod, 3 m long, at one end and the figure is 18 kg m². Compare the coefficients: for one and the same rod, moving the axis from the middle to the end makes I four times larger.

### Comparing with a point mass

A 3 kg point mass 2 m from the axis has I = 12 kg m². Treating an extended object as a point at its outer edge would overstate the value, since much of its material lies closer in.

### Assumptions behind the numbers

Each body is taken as rigid and of uniform density. Rods are thin, with negligible width. The sphere is solid, so a hollow ball needs a different coefficient, as does a ring or hoop.

Only the axes listed are available. A disc spun about a diameter, or a rod pivoted part of the way along, is not covered. For a compound object, work out each part about the same axis and add the results. To go further, the moment of inertia links to torque through τ = Iα and to rotational kinetic energy through ½Iω².
