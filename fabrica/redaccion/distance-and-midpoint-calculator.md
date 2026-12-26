---
tema: calc-distancia-punto-medio-us
titulo: Two points on the coordinate plane: how far, and what's halfway
h1: Distance and Midpoint Calculator for Two Points
titulo_seo: Distance and Midpoint Calculator for the Coordinate Plane
descripcion: Enter two ordered pairs to get the distance between them with the Pythagorean theorem, plus the midpoint of the segment as the average of the endpoints.
entradilla: Type the x and y values of both points and get the length of the segment along with the point that splits it in half.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Plot two points and join them. That segment is the hypotenuse of a right triangle whose legs run parallel to the axes, so its length follows from the Pythagorean theorem:

**d = √(Δx² + Δy²)**

Here Δx is the horizontal change and Δy the vertical change. The midpoint asks a different question and uses an easier tool: average the two x-coordinates, then average the two y-coordinates.

### Worked example with negative numbers

Start at (-2, 3) and end at (4, -5). Going across, you move 6 units. Going up and down, the change is -8, meaning eight units downward. Squaring removes the sign, and the distance is 10. The midpoint is (1, -1).

The common slip is subtracting a negative. From -2 to 4 is 4 − (-2), which is 6, not 2. Sketching the points first makes that mistake easy to spot.

### More pairs to practice on

- (1, 2) and (4, 6): legs of 3 and 4, distance 5, midpoint (2.50, 4).
- (1, 1) and (2, 2): the distance is √2, about 1.41, with midpoint (1.50, 1.50).
- (-8, 0) and (7, 8): changes of 15 and 8 give 17, and halfway is (-0.50, 4).
- (0.5, 1.5) and (2, 3.5): distance 2.50, midpoint (1.25, 2.50).

Feeding in the same point twice, such as (5, -7), returns a distance of 0 and a midpoint that is simply that point.

### Does the order matter?

No. Swapping which point you call first flips the sign of Δx and Δy, but their squares are unchanged, and an average is the same in either order. What you must not do is mix coordinates, pairing an x from one point with a y as if they belonged together in the subtraction.

### Reading the answer

The distance is measured in the same units as the axes. It is only meaningful as a straight-line length if both axes use one scale. The result is a direct path, not the route you would walk along city blocks, and it assumes a flat plane rather than the curved surface of the Earth, so latitude and longitude should not be entered as ordinary x and y values. If your teacher wants an exact answer, leave the square root in radical form.
