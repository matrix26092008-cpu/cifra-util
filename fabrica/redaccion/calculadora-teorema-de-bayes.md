---
tema: calc-bayes
titulo: Revisar una probabilidad cuando llega un dato nuevo
h1: Teorema de Bayes: calculadora de probabilidad condicionada
titulo_seo: Teorema de Bayes: probabilidad condicionada y total
descripcion: Introduce la probabilidad previa y las dos condicionadas para obtener la probabilidad total de la prueba y la probabilidad actualizada por el teorema de Bayes.
entradilla: Un resultado positivo no significa lo que parece si el suceso es raro. Con tres números se puede saber cuánto cambia realmente tu estimación.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
Hay dos sucesos: A, lo que quieres saber, y B, lo que observas. Necesitas P(A), la probabilidad previa; P(B|A), la de observar B cuando A es cierto; y P(B|no A), la de observarlo cuando no lo es.

### Los dos pasos
Primero, probabilidad total: P(B) = P(B|A)·P(A) + P(B|no A)·(1 − P(A)). Después, Bayes: P(A|B) = P(B|A)·P(A) / P(B).

### La paradoja de la prueba fiable
Una condición afecta con probabilidad 0,01. El test la detecta con 0,99 y da falso positivo con 0,05. La probabilidad de un positivo es 0,06, pero la de tener la condición habiendo dado positivo es de solo **0,17**. La razón es que los sanos son tantos que sus falsos positivos superan con creces a los verdaderos.

### Cuando la previa está equilibrada
Con P(A) = 0,5, P(B|A) = 0,8 y P(B|no A) = 0,2, el resultado es 0,80. La observación desplaza mucho la creencia inicial.

En cambio, si las dos condicionadas son iguales, como 0,5 y 0,5 con previa 0,3, la probabilidad sigue en 0,30: B no aporta información sobre A.

### Certezas previas
Si partes de P(A) = 0, ninguna observación la moverá, y lo mismo sucede partiendo de 1. Bayes actualiza grados de duda, no convierte lo imposible en posible.

### Errores a evitar
No confundas P(A|B) con P(B|A): en el ejemplo médico son 0,17 y 0,99. Comprueba que las cifras estén entre 0 y 1, no en tanto por ciento, y que la previa corresponda a la población de la que sale el caso; una persona con síntomas no parte de la misma que alguien cribado al azar. Para encadenar dos pruebas, usa el resultado como nueva previa solo si son independientes una vez fijado A. La calculadora trabaja con A y su contrario; si hay tres o más hipótesis excluyentes, amplía a mano la suma del denominador.
