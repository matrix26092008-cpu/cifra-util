---
tema: calc-distancia-punto-medio-gb
titulo: Length and middle of a line segment, in two or three dimensions
h1: Distance between two points and midpoint, in 2D or 3D
titulo_seo: Distance between two points calculator with midpoint
descripcion: Work out the length of the line segment joining two points and the coordinates of its midpoint, for flat (x, y) problems or three-dimensional vectors.
entradilla: Give the coordinates of each end, adding z values if the problem is in space, to find the length and the midpoint.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

In position-vector language, the displacement from A to B is found by subtracting a from b. The distance is the magnitude of that vector, and the midpoint has position vector ½(a + b). The coordinate version is the same calculation written one component at a time:

**d = √(Δx² + Δy² + Δz²)**

For a flat problem, simply leave the z terms out.

### A three-dimensional case

Let A be the origin and B the point (2, 3, 6). The components of the displacement are 2, 3 and 6. Their squares add to a perfect square, giving a length of exactly 7. The midpoint is (1, 1.50, 3): each coordinate of B halved, because one end is at the origin.

Now try A(-1, 2, 3) and B(3, 2, 0). The differences are 4, 0 and -3. Nothing changes in the y direction, the length is 5 and the midpoint is (1, 2, 1.50). A zero component like this means the segment lies in a plane parallel to two of the axes' directions.

### Flat examples

From (1, 2) to (4, 6) the familiar 3, 4, 5 triangle appears, with midpoint (2.50, 4). The points (-8, 0) and (7, 8) are 17 apart and centred on (-0.50, 4). When the points are (-2, 3) and (4, -5), the length is 10.

### Where the midpoint helps

If you are told that a segment is a diameter of a circle, its midpoint is the centre and half its length is the radius. The same pair of formulae also tests whether quadrilateral diagonals bisect one another: compute both midpoints and see whether they agree.

### Working backwards

Suppose you know one end and the midpoint. Double the midpoint coordinates and subtract the known end to get the missing one. The calculator does not run in this direction, but you can enter your answer as the second point and confirm that the midpoint matches.

### Presenting your answer

Non-integer lengths are rounded here; √2, for instance, appears as 1.41. Keep the surd in intermediate steps so that rounding errors do not build up, and quote units only if the question gave them. A distance can never be negative, while midpoint coordinates certainly can.
