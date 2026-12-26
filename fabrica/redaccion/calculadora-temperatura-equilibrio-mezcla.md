---
tema: calc-temperatura-equilibrio-mezcla
titulo: Lo que un cuerpo cede, el otro lo recibe
h1: Temperatura final de una mezcla: calculadora de equilibrio
titulo_seo: Temperatura de equilibrio de una mezcla: calculadora
descripcion: Calcula la temperatura final al juntar dos líquidos o cuerpos conociendo masa, calor específico y temperatura de cada uno, y el calor que se transfiere.
entradilla: Indica masa, calor específico y temperatura de las dos partes para saber en qué punto se igualan y cuánta energía pasa de una a otra.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Al juntar algo caliente con algo frío, la energía pasa del primero al segundo hasta que ambos marcan lo mismo. Si no se escapa nada al exterior, lo que pierde uno es exactamente lo que gana el otro.

### La cuenta

De ese balance se despeja la temperatura final:

**Tf = (m1·c1·T1 + m2·c2·T2) / (m1·c1 + m2·c2)**

Es una media ponderada. El peso de cada parte no es solo su masa, sino el producto de la masa por el calor específico, llamado capacidad calorífica.

### Ejemplo con dos sustancias distintas

Cuerpo 1: 1 kg, c = 4000 J/(kg·°C), a 80 °C. Cuerpo 2: 2 kg, c = 1000 J/(kg·°C), a 20 °C.

La mezcla acaba a **60,00 °C**. El primero baja 20 grados, el segundo sube 40 y se transfieren 80.000,00 J, que son 80,00 kJ.

Observa que el resultado queda mucho más cerca de la temperatura inicial del cuerpo 1, aunque pesa la mitad: su capacidad calorífica es el doble.

### Intuiciones que conviene comprobar

- Dos porciones iguales del mismo líquido, a 90 °C y 10 °C, terminan en 50,00 °C.
- Tres kilos a 0 °C con un kilo a 100 °C de la misma sustancia dan 25,00 °C: manda la parte grande.
- Si las dos partes ya están a 30 °C, no hay intercambio y el calor es 0,00.
- También valen temperaturas negativas: a partes iguales, −10 °C y −30 °C quedan en −20,00 °C.

### Cómo interpretar el signo

El calor se expresa como el cedido por el cuerpo 1. Un valor negativo indica que en realidad lo ha recibido, porque era el más frío.

### Cuándo deja de servir

La fórmula supone que no hay cambios de estado. Si aparece hielo que funde o agua que hierve, parte de la energía se emplea en ese proceso y hay que añadir el calor latente. Tampoco cuenta lo que absorbe el recipiente ni las pérdidas al aire, por lo que en un experimento casero la temperatura medida suele apartarse de la teórica. Usa la misma unidad de calor específico en las dos casillas y expresa las masas en kilogramos; las masas y los calores específicos han de ser positivos.
