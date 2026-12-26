---
tema: calc-distancia-punto-recta
titulo: De la ecuación general a la perpendicular más corta
h1: Distancia de un punto a una recta: calculadora y proyección
titulo_seo: Distancia de un punto a una recta: calculadora online
descripcion: Halla la distancia de un punto a una recta del plano y el pie de la perpendicular con la ecuación general ax + by + c = 0, fórmula y ejemplo paso a paso.
entradilla: Escribe la recta en forma general y las coordenadas del punto; verás a qué distancia está y dónde cae su proyección.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

En geometría métrica de Bachillerato, «distancia» de un punto a una recta quiere decir la menor de todas las posibles. Se alcanza siguiendo la perpendicular, y el lugar donde esta corta a la recta se llama pie o proyección ortogonal del punto.

### Ejemplo resuelto

Queremos saber a qué distancia está P(4, 7) de la recta 3x + 4y − 5 = 0.

Primero se sustituyen las coordenadas en el miembro izquierdo, y sale 35,00. Después se calcula el módulo del vector normal (3, 4), que es 5,00. Dividiendo:

**d = 35 / 5 = 7,00 unidades**

Para el pie H se usa el parámetro t, que es el valor sustituido entre a² + b², y se resta a P el vector (a·t, b·t). El resultado es H(−0,20; 1,40). Puedes verificarlo metiendo H en la recta: debe dar cero.

### La fórmula general

d = |a·x0 + b·y0 + c| / √(a² + b²)

El valor absoluto está ahí porque la sustitución puede salir negativa según el semiplano en que se encuentre el punto. En el caso de x − y = 0 con P(0, 2) se obtiene −2,00 antes de tomar módulo, y la distancia final es 1,41, con proyección en (1, 1).

### Antes de teclear

- Pasa todos los términos a un lado. Una recta dada como y = mx + n se escribe mx − y + n = 0.
- Si la tienes en forma paramétrica o continua, conviértela primero a la general.
- Respeta los signos de c: en x − 3 = 0 vale −3.
- No pueden ser a y b nulos a la vez.

### Rectas verticales y puntos contenidos

Las rectas paralelas a los ejes no dan problemas, algo que no ocurre con la forma explícita. Con x − 3 = 0 y el punto (−2, 5), la distancia es 5,00 y el pie, (3, 5).

Cuando el punto pertenece a la recta, como (1, 2) en 2x + y − 4 = 0, el resultado es 0,00.

### Alcance

La herramienta trabaja en dos dimensiones. No calcula distancias en el espacio ni a planos. Si buscas la separación entre dos rectas paralelas, elige un punto cualquiera de una de ellas e introduce la otra como recta: ese número es la distancia entre ambas. Los decimales se muestran redondeados a dos cifras, de modo que un 1,41 puede ser en realidad una raíz cuadrada.
