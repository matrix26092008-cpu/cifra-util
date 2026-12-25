---
tema: calc-snells-law-us
titulo: How light bends at a boundary between two materials
h1: Snell's law calculator: refraction and critical angle
titulo_seo: Snell's Law Calculator: Refraction and Critical Angle
descripcion: Enter two refractive indices and an angle of incidence to get the refracted angle, the critical angle and a warning for total internal reflection.
entradilla: Angles here are measured from the normal, the line perpendicular to the surface, not from the surface itself.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### The relationship

Snell's law reads n1·sin θ1 = n2·sin θ2, the form printed on physics reference tables. Solving for the unknown gives θ2 = arcsin(n1·sin θ1 / n2). The index n describes how much a material slows light compared with a vacuum, so it starts at 1.

### Into a slower medium

Send a ray from a medium with index 1 into one with index 1.5 at 30°. The refracted angle is 19.47°: the ray swings toward the normal. Choose a second index of about 1.73 with a 60° entry and it emerges at 30°, a change of 30 degrees in direction.

### Out of a slower medium

Reverse the trip, from 1.5 to 1, at 30°. Now the ray bends away from the normal and leaves at 48.59°. The critical angle for this pair is θc = arcsin(n2/n1) = 41.81°.

Raise the incidence to 45° and the equation would require a sine larger than 1. No refracted ray exists; the light reflects back inside. The calculator flags this as total internal reflection and displays the incidence angle, 45°, instead of a refraction angle. Read the flag before you copy the number.

With indices 2 and 1 at 30°, you sit right at the critical angle and the refracted ray skims the surface at 90°.

### Quick checks

- Equal indices, such as 1.4 and 1.4, leave a 50° ray at 50°.
- A ray hitting straight on, at 0°, does not bend, whatever the materials.
- Total internal reflection is possible only when n1 is greater than n2.

### Limits

The inputs accept indices from 1 to 10 and incidence angles from 0° to 90°. The model handles one flat boundary and one color of light. It does not tell you what fraction of the light is reflected, and it ignores dispersion, so a prism problem needs a separate run for each surface and each wavelength's index. For a slab with parallel faces, use the first result as the incidence angle of the second boundary and swap the indices.
