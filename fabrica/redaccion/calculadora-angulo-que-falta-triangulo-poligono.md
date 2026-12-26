---
tema: calc-angulos-poligono-triangulo
titulo: Cómo sacar el ángulo desconocido de una figura plana
h1: Calculadora del ángulo que falta en un triángulo o polígono
titulo_seo: Ángulo que falta en un triángulo o polígono: calculadora
descripcion: Halla el ángulo que falta en un triángulo, cuadrilátero, pentágono o hexágono y comprueba cuánto suman sus ángulos interiores, con ejemplos resueltos.
entradilla: Escribe el número de lados y los ángulos que ya conoces: el que queda se obtiene restando a la suma total.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Los ángulos interiores de un polígono no pueden valer cualquier cosa a la vez: su total depende solo de cuántos lados tiene. Si conoces todos menos uno, el último queda determinado.

### La cuenta en dos pasos

1. Calcula la suma de la figura: (n − 2) · 180°, siendo n el número de lados.
2. Réstale los ángulos conocidos.

El «n − 2» es el número de triángulos en que se puede trocear el polígono trazando diagonales. De ahí salen 180° para el triángulo, 360° para el cuadrilátero, 540° para el pentágono y 720° para el hexágono.

### Ejemplo con un triángulo

Un triángulo tiene un ángulo de 50° y otro de 60°. Juntos suman 110°, así que el tercero mide 180° − 110° = **70°**.

Su ángulo exterior es de 110°, justo la suma de los otros dos. No es casualidad: interior y exterior forman un llano.

### Ejemplo con un cuadrilátero

Con tres ángulos rectos, que suman 270°, el cuarto es de 90°. La figura es por fuerza un rectángulo, aunque los ángulos no dicen si además es un cuadrado.

### Cuando el resultado pasa de 180°

En un hexágono con cinco ángulos de 100° se acumulan 500°. El sexto mide 220°: es un ángulo cóncavo y la figura tiene un vértice hundido hacia dentro. El cálculo es correcto, pero en un ejercicio sobre polígonos convexos un valor así delata un dato mal copiado.

### Condiciones para usarla

- Solo puede faltar un ángulo. Con dos incógnitas necesitas otra pista, como que sean iguales.
- Los ángulos van en grados; admiten decimales, como 30,5° y 89,5°, que dejan 60° para el tercero.
- Si lo que has introducido ya alcanza o supera el total, no existe tal polígono.
- No calcula lados, perímetros ni áreas.
- Las figuras cuyos lados se cruzan no siguen esta regla.

Antes de dar por bueno el resultado, suma de nuevo todos los ángulos, incluido el hallado: deben coincidir exactamente con el total de su número de lados.
