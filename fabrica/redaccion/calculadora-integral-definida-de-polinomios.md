---
tema: calc-integral-definida-polinomio
titulo: Regla de Barrow sin confundir integral y área
h1: Calculadora de integrales definidas de polinomios y áreas
titulo_seo: Integral definida de un polinomio y área: calculadora
descripcion: Integra un polinomio entre dos límites con la regla de Barrow y halla el área entre la curva y el eje X, con los cortes, el valor medio y la gráfica.
entradilla: Comprueba tus ejercicios de Matemáticas II: obtienes por separado el valor de la integral y la superficie que encierra la curva.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

### El primer paso: una primitiva

Para cada término c·xᵏ se sube el exponente una unidad y se divide por el nuevo. Con la primitiva F ya escrita, la regla de Barrow resta su valor en el límite inferior al del superior. No hace falta añadir la constante, porque se cancela.

### Dos ejemplos que parecen iguales y no lo son

**La curva cruza el eje.** En x³ − x entre −1 y 1 (coeficientes «1 0 -1 0») hay un lóbulo arriba y otro abajo, simétricos. La integral es **0,00** y el área es 0,50. En x = 0 la función cambia de signo, y ahí hay que partir el cálculo.

**La curva solo toca el eje.** En x² − 2x + 1 entre 0 y 2 (coeficientes «1 -2 1») el polinomio nunca es negativo. Integral y área valen lo mismo, 0,67, y no es necesario dividir el intervalo aunque haya una raíz dentro.

### Cómo plantear un área en el examen

1. Iguala el polinomio a cero y quédate con las raíces que caigan entre a y b.
2. Comprueba en cuáles cambia el signo.
3. Aplica Barrow en cada tramo.
4. Suma los valores absolutos.

Saltarse el primer punto es el fallo que convierte un área correcta en una integral que no contesta a la pregunta.

### Qué admite la herramienta

Hasta 6 coeficientes, o sea, grado 5 como máximo, ordenados desde el término principal y con ceros en los huecos. Si escribes el límite superior menor que el inferior, la integral cambia de signo, pero el área se mantiene: con x², de 0 a 3 da 9 y de 3 a 0 da −9. El área entre dos funciones se obtiene restándolas primero a mano e introduciendo la diferencia. No resuelve integrales indefinidas paso a paso, ni impropias, ni funciones racionales o trigonométricas. Las raíces se aproximan numéricamente; si en tu ejercicio son irracionales, escríbelas con su expresión exacta y no con los decimales redondeados de la pantalla.
