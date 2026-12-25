---
tema: calc-sistema-ecuaciones-3x3
titulo: Tres incógnitas: una solución, ninguna o infinitas
h1: Sistema de ecuaciones 3x3: resolver y discutir por rangos
titulo_seo: Sistema de ecuaciones 3x3: resolver por Gauss-Jordan
descripcion: Introduce los coeficientes de tres ecuaciones lineales y averigua si el sistema tiene solución única, ninguna o infinitas, con el método de Gauss-Jordan.
entradilla: No basta con encontrar x, y, z. A veces no existen y otras hay demasiadas. La herramienta distingue las tres situaciones comparando rangos.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
El método de Gauss-Jordan combina filas hasta dejar la matriz lo más escalonada posible. Permitido: cambiar el orden de las ecuaciones, multiplicar una por un número distinto de cero y sumarle un múltiplo de otra. Nada de eso altera las soluciones.

### Cómo se discute
Se comparan el rango de la matriz de coeficientes, A, y el de la ampliada con los términos independientes.

- Ambos valen 3: hay solución única.
- El de la ampliada es mayor: sistema incompatible.
- Coinciden pero son menores que 3: infinitas soluciones.

### Un sistema determinado
Para x + y + z = 6, 2x − y + z = 3 y x + 2y − z = 2 se obtiene **x = 1, y = 2, z = 3**. Sustituir en las tres ecuaciones es la forma más segura de confirmar el resultado.

Otro caso, 2x + y − z = 8, −3x − y + 2z = −11 y −2x + y + 2z = −3, tiene por solución x = 2, y = 3, z = −1.

### Cuando algo se rompe
Si una ecuación dice x + y + z = 1 y otra x + y + z = 2, se contradicen. Con x − y = 0 como tercera, el rango es 2 y el ampliado 3: no hay solución.

Distinto es que una ecuación repita información. En el sistema x + y + z = 3, x − y + z = 1, 2x + 2z = 4, la última es la suma de las anteriores, así que queda 1 parámetro libre. Si las tres son múltiplos de x + y + z = 1, el rango es 1 y hay 2 parámetros.

### Decimales y precauciones
El sistema con coeficientes 0,1; 0,2; 0,3 en la primera fila, 0,4; 0,5; 0,6 en la segunda y 0,7; 0,8; 0,9 en la tercera, con términos 0,6, 1,5 y 2,4, parece único pero no lo es: resulta indeterminado. Coeficientes casi dependientes hacen que pequeñas variaciones de los datos muevan mucho la solución, algo que conviene vigilar si proceden de mediciones. Solo se admiten ecuaciones lineales, sin productos entre incógnitas ni potencias, y los parámetros del enunciado deben sustituirse por un valor concreto antes de calcular.
