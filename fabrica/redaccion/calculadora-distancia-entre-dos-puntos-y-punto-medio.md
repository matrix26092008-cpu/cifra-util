---
tema: calc-distancia-punto-medio
titulo: Del plano al espacio: medir un segmento y hallar su centro
h1: Distancia entre dos puntos y punto medio de un segmento
titulo_seo: Distancia entre dos puntos y punto medio: calculadora
descripcion: Introduce dos puntos con dos o tres coordenadas y obtén la distancia que los separa, las diferencias en cada eje y las coordenadas del punto medio.
entradilla: Con las coordenadas de A y B tienes la longitud del segmento que los une y el punto que lo parte en dos mitades iguales.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Un temario de geometría analítica suele pedir estas dos cosas juntas porque parten de los mismos datos, aunque se calculan de manera opuesta: en una se restan las coordenadas y en la otra se suman.

### Las fórmulas

**Distancia:** d = √(Δx² + Δy² + Δz²), donde cada Δ es la coordenada de B menos la de A.

**Punto medio:** la semisuma de las coordenadas, eje por eje.

### Resolución en el plano

Sean A(0,5; 1,5) y B(2; 3,5).

- En horizontal hay una separación de 1,50 y en vertical de 2,00.
- La distancia resulta **2,50**.
- El punto medio es M(1,25; 2,50).

Al tener decimales, conviene separar las coordenadas con punto y coma para no confundirlas.

### Un caso con tres ejes

Ahora A(−1, 2, 3) y B(3, 2, 0). La coordenada y es igual en ambos, así que Δy vale 0 y no aporta nada. Quedan Δx = 4 y Δz = −3, con distancia 5,00 y punto medio M(1; 2; 1,50).

Deja vacíos los dos campos de z si tu problema es plano: se toman como cero.

### Comprobaciones rápidas

La distancia de M a A debe ser la mitad de d, igual que la de M a B. Además, el signo de cada Δ indica el sentido en que te mueves de A a B, pero desaparece al elevar al cuadrado. Por eso da lo mismo qué punto llames primero.

Si A y B coinciden, el segmento se reduce a un punto y la longitud es cero.

### Redondeo y alcance

Muchas distancias son raíces no exactas: entre (1, 1) y (2, 2) verás 1,41, aunque en un examen puede preferirse dejar indicada la raíz de 2.

La calculadora mide en línea recta, con ejes perpendiculares y la misma escala en todos. No sirve para kilómetros por carretera ni para latitudes y longitudes, que requieren tener en cuenta la curvatura terrestre. Cada coordenada puede ir de menos un millón a un millón.
