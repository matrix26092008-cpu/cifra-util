---
tema: calc-poligono-regular
titulo: Todas las medidas de un polígono regular con dos datos
h1: Polígono regular: calculadora de ángulos, apotema y área
titulo_seo: Calculadora de polígonos regulares: apotema, área, ángulos
descripcion: Halla ángulo interior, exterior y central, suma de ángulos, perímetro, apotema, radio y área de un polígono regular a partir del número de lados y su longitud.
entradilla: Di cuántos lados tiene la figura y cuánto mide uno: aparecen sus ángulos, el perímetro, la apotema, el radio y la superficie.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

El área de un polígono regular se suele resumir como perímetro por apotema entre 2. La dificultad está en que la apotema casi nunca viene en el enunciado, y hay que sacarla del lado.

### Trocear la figura

Une el centro con los vértices y tendrás n triángulos isósceles iguales. La altura de cada uno es la apotema y los lados iguales son el radio. De ahí:

- a = l/(2·tan(π/n))
- R = l/(2·sen(π/n))
- A = P·a/2, con P = n·l

El ángulo central mide 360°/n, igual que el exterior. El interior es (n − 2)·180°/n y todos los interiores suman (n − 2)·180°.

### Un caso resuelto: el pentágono

Para 5 lados de longitud 1, cada ángulo interior mide 108,00° y la suma llega a 540,00°. El ángulo exterior y el central son de 72,00°. El perímetro es 5,00, la apotema 0,69, el radio 0,85 y el área **1,72**.

### Del triángulo al dodecágono

Un triángulo de lado 2 tiene ángulos de 60,00°, apotema 0,58, radio 1,15 y área 1,73. Un cuadrado de lado 5: apotema 2,50 y área 25,00. En el hexágono de lado 10 el radio mide también 10,00, la apotema 8,66 y la superficie 259,81.

Con lado 1, el octógono ocupa 4,83 y el de 12 lados, 11,20. Al añadir vértices, el ángulo interior se abre (135,00° y 150,00° en estos dos) y la figura se parece cada vez más a un círculo.

### Para no equivocarte

La apotema va al punto medio de un lado; el radio, a un vértice. Por eso la apotema es siempre la menor de las dos. Si haces las cuentas con la calculadora de mano, comprueba que esté en el mismo modo angular que usas, radianes si escribes π/n.

Los resultados lineales salen en la unidad del lado y el área en esa unidad al cuadrado. Nada de esto sirve para polígonos con lados o ángulos desiguales, que se resuelven descomponiéndolos en triángulos. Y como se muestran dos decimales, rehacer el área con la apotema redondeada puede desviar ligeramente la última cifra.
