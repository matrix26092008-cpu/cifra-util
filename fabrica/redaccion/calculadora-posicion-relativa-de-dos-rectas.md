---
tema: calc-posicion-relativa-rectas
titulo: Secantes, paralelas o coincidentes: cómo distinguir dos rectas
h1: Calculadora de posición relativa de dos rectas en el plano
titulo_seo: Posición relativa de dos rectas: calculadora con ángulo
descripcion: Comprueba si dos rectas del plano se cortan, son paralelas o coinciden, y obtén el punto de intersección y el ángulo que forman a partir de sus ecuaciones.
entradilla: Escribe los coeficientes de las dos ecuaciones generales y conocerás cómo se relacionan las rectas.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Dos rectas de un mismo plano solo admiten tres situaciones: un punto en común, ninguno o todos. Los coeficientes permiten saberlo sin dibujar nada.

### Prepara las ecuaciones

Cada recta debe estar en forma general, a·x + b·y + c = 0. Si tienes y = 2x − 1, pásalo todo a un lado: 2x − y − 1 = 0.

### El determinante decide

Se calcula det = a₁b₂ − a₂b₁.

- Si es distinto de 0, las rectas son **secantes**.
- Si vale 0, comparten dirección. Serán **coincidentes** cuando una ecuación sea múltiplo de la otra, término independiente incluido, y **paralelas** en caso contrario.

Para las secantes, el corte es x = (b₁c₂ − b₂c₁)/det, y = (a₂c₁ − a₁c₂)/det. El ángulo cumple tan θ = |det|/|a₁a₂ + b₁b₂|.

### Ejemplo de corte oblicuo

Sean 2x − y − 1 = 0 y x + y − 5 = 0. El determinante es 3, el punto común es (2, 3) y las rectas forman un ángulo de **71,57°**. Puedes verificarlo sustituyendo el punto en ambas ecuaciones: las dos dan 0.

### Dos casos que se confunden

Las rectas x + 2y − 4 = 0 y 2x + 4y + 6 = 0 tienen determinante 0 y son paralelas. En cambio, x − 3y + 2 = 0 y −2x + 6y − 4 = 0 son la misma recta, porque la segunda es la primera multiplicada por −2.

### Perpendiculares

Cuando a₁a₂ + b₁b₂ = 0, la tangente no está definida y el ángulo es de 90°. Ocurre, por ejemplo, con 3x − 4y + 5 = 0 y 4x + 3y − 10 = 0, que se cortan en (1, 2).

### Ten en cuenta

La herramienta trabaja en el plano: en el espacio existiría además la posibilidad de rectas que se cruzan sin tocarse. En cada ecuación, a y b no pueden ser ambos nulos, pues entonces no representa una recta. El ángulo mostrado es el agudo o recto; su suplementario es el otro que se ve en el dibujo.
