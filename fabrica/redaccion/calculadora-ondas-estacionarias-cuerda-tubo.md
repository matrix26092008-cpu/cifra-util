---
tema: calc-ondas-estacionarias
titulo: Armónicos en cuerdas y tubos sonoros
h1: Calculadora de ondas estacionarias en cuerdas y tubos
titulo_seo: Ondas estacionarias: armónicos de cuerdas y tubos sonoros
descripcion: Calcula la frecuencia de cada armónico, la longitud de onda, los nodos y los vientres en una cuerda fija, un tubo abierto o un tubo cerrado por un extremo.
entradilla: Indica si es cuerda, tubo abierto o cerrado, su longitud, la velocidad de la onda y el número de armónico.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Una onda queda «estacionaria» cuando solo encajan en el medio ciertas longitudes de onda. Lo que decide cuáles es lo que pasa en los extremos: un punto sujeto no puede moverse y es un nodo, mientras que la boca abierta de un tubo vibra al máximo y es un vientre.

### Dos familias de fórmulas

| Sistema | Frecuencia | Valores de n |
|---|---|---|
| Cuerda fija en ambos extremos | f = n·v/(2L) | 1, 2, 3… |
| Tubo abierto por los dos lados | f = n·v/(2L) | 1, 2, 3… |
| Tubo con un extremo cerrado | f = n·v/(4L) | solo impares |

L va en metros y v en metros por segundo. En los tres casos la longitud de onda es v dividida entre f.

### Un tubo cerrado en su tercer armónico

Sea un tubo de 0,85 m con una velocidad del sonido de 340 m/s. La fundamental es de 100 Hz, así que para n = 3 la frecuencia es **300 Hz**. La longitud de onda resulta 1,13 m y dentro del tubo se cuentan 2 nodos y 2 vientres de desplazamiento.

Si pides n = 2 en este montaje, la calculadora lo rechaza: los armónicos pares no existen en un tubo cerrado por un lado.

### Cuerda y tubo abierto se parecen, pero no son iguales

Comparten frecuencias, no el dibujo. Una cuerda de 2 m con ondas a 200 m/s vibrando en n = 10 tiene 500 Hz, 11 nodos y 10 vientres. En un tubo abierto los papeles se invierten: con 0,5 m, 340 m/s y n = 2 suenan 680 Hz, con 2 nodos y 3 vientres.

La fundamental de una cuerda de 0,5 m a 340 m/s es también de 340 Hz, con una longitud de onda de 1 m, el doble de la cuerda.

### Cuidado con la velocidad

En la cuerda, v es la velocidad de la onda transversal, que depende de la tensión y de la masa por unidad de longitud; debes traerla calculada. En los tubos es la del sonido en el gas, que cambia con la temperatura.

### Simplificaciones

El modelo es el ideal: no incluye la corrección de boca de los tubos reales, ni amortiguamiento, ni la rigidez de la cuerda. Tampoco calcula la amplitud en cada punto. Se admiten armónicos hasta el orden que permite el formulario, con longitudes y velocidades positivas.
