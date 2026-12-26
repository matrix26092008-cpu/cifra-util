---
tema: calc-esperanza-matematica
titulo: Esperanza, varianza y desviación de una variable discreta
h1: Calculadora de esperanza matemática y varianza
titulo_seo: Calculadora de esperanza matemática y varianza online
descripcion: Introduce los valores de una variable aleatoria discreta y sus probabilidades para obtener la esperanza, la varianza y la desviación típica.
entradilla: Dos listas, valores y probabilidades, bastan para resumir una distribución discreta.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---
Cuando un resultado depende del azar, interesa saber alrededor de qué número se equilibra y cuánto suele apartarse de él. Eso es lo que miden la esperanza y la varianza.

### Fórmulas

- E(X) = Σ x·p, la media ponderada por las probabilidades.
- V(X) = Σ (x − E(X))²·p.
- σ = √V(X), la desviación típica, en las mismas unidades que la variable.

### Ejemplo con tres valores

Una variable toma 10, 20 y 30 con probabilidades 0,2, 0,5 y 0,3. La esperanza es 2 + 10 + 9 = **21**. La varianza resulta 49 y la desviación típica, 7.

### Éxito o fracaso

Si X vale 1 con probabilidad 0,3 y 0 con probabilidad 0,7, la media es 0,3. Como el cuadrado de 0 y de 1 no cambia, E(X²) también es 0,3, y restando 0,09 queda una varianza de 0,21, con σ igual a 0,46.

### Otros casos para comparar

Con un dado equilibrado de seis caras, la esperanza es 3,5, un número que ninguna cara muestra; la varianza es 2,92 y la desviación, 1,71. En la variable con valores 0, 1, 2 y 3 propia del recuento de caras al lanzar tres monedas, se obtiene media 1,5 y varianza 0,75.

En un juego donde se pierde 1 con probabilidad alta y se ganan 35 rara vez, la esperanza sale −0,03: ligeramente desfavorable a la larga, aunque una partida suelta pueda dar un premio grande. Su varianza, 34,08, delata esa dispersión.

Si solo hay un valor posible, por ejemplo 7 con probabilidad 1, no existe variación: la varianza es cero.

### Antes de calcular

Las probabilidades deben ser no negativas, sumar 1 y aparecer en el mismo orden que los valores. Con fracciones periódicas, como un sexto, escribe bastantes decimales para que la suma no se desvíe.

La calculadora trabaja con una lista finita de resultados. No trata variables continuas, que requieren integrales, ni estima nada a partir de datos observados: si tienes una muestra de mediciones, lo que necesitas es la media y la varianza muestrales, que se calculan de otra manera.
