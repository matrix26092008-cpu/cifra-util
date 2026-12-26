---
tema: calc-campo-magnetico-hilo-solenoide
titulo: Cómo cambia el campo magnético con la forma del conductor
h1: Calculadora del campo magnético de un hilo, espira o solenoide
titulo_seo: Campo magnético de hilo, espira y solenoide: calculadora
descripcion: Calcula el campo magnético de un hilo recto, el centro de una espira o el interior de un solenoide, con las fórmulas de Bachillerato y un ejemplo resuelto.
entradilla: Elige entre hilo, espira o solenoide, escribe la intensidad y las medidas en centímetros y obtén B en microteslas.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Toda corriente eléctrica crea un campo magnético a su alrededor, pero su valor depende de la geometría. En Física de Bachillerato se trabajan tres montajes clásicos, y los tres comparten la constante μ0, la intensidad I y una longitud que aparece en el denominador.

### Las tres expresiones

- **Hilo recto y largo:** B = μ0·I/(2π·d), siendo d la distancia perpendicular al hilo.
- **Centro de una espira o bobina plana:** B = μ0·N·I/(2R), con N vueltas de radio R.
- **Interior de un solenoide:** B = μ0·μr·N·I/L, donde L es su longitud y μr la permeabilidad relativa del núcleo.

Fíjate en que en el hilo aparece π y en la espira no: es un error habitual intercambiar las dos fórmulas.

### Ejemplo con una bobina plana

Tenemos 50 vueltas de 5 cm de radio por las que circulan 2 A. Antes de sustituir conviene pasar el radio a metros, algo que la calculadora hace sola. El campo en el centro resulta **1256,64 µT**.

Si la misma fórmula se aplica a una sola espira de 10 cm de radio con 5 A, salen 31,42 µT. Como B es proporcional a N, añadir vueltas es una forma directa de reforzar el campo sin subir la corriente.

### Qué ocurre en un solenoide

Con 500 espiras, 25 cm de longitud, 2 A y núcleo de aire (μr = 1), hay 2000 espiras por metro y el campo interior vale 5026,55 µT, es decir, 5,03 mT. Con 100 espiras en 20 cm, 0,5 A y μr = 200, se obtienen 62.831,85 µT.

### Comprobación con el hilo

Un conductor con 20 A medido a 2 cm da 200,00 µT. Con 5 A y a 10 cm, el valor baja a 10,00 µT. La dirección del vector es tangente a las circunferencias que rodean el hilo y su sentido se obtiene con la regla de la mano derecha.

### Condiciones de validez

Las expresiones son ideales. La del hilo supone que es mucho más largo que la distancia al punto. La de la espira solo sirve en su centro, no en otros puntos del plano ni del eje. La del solenoide presupone un arrollamiento apretado y largo frente a su diámetro, y falla cerca de los extremos. Además, en un núcleo de hierro μr no es realmente constante, de modo que el número que introduzcas marcará la calidad del resultado. La calculadora devuelve únicamente el módulo y no suma campos de varios conductores; para eso hay que componer los vectores aparte.
