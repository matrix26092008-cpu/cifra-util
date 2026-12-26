---
tema: calc-ley-velocidad-reaccion
titulo: Velocidad, constante k y orden a partir de datos
h1: Calculadora de la ley de velocidad y el orden de reacción
titulo_seo: Ley de velocidad: calcula v, k y el orden de reacción
descripcion: Aplica v = k·[A]^m·[B]^n para hallar la velocidad o la constante, o deduce el orden respecto de un reactivo comparando dos experimentos de cinética.
entradilla: Tres modos de trabajo para los problemas de cinética química: calcular la velocidad, despejar la constante o averiguar un orden parcial.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

La rapidez de una reacción suele depender de cuánto reactivo hay disponible. La ley de velocidad lo expresa así:

**v = k·[A]ᵐ·[B]ⁿ**

Las concentraciones van en mol/L y la velocidad en mol/(L·s). Los exponentes m y n son los órdenes parciales, y su suma es el orden total.

### El orden no se lee en la ecuación ajustada

Los coeficientes estequiométricos no tienen por qué coincidir con m y n. Los órdenes se obtienen experimentalmente, cambiando una concentración y observando qué le pasa a la velocidad.

### Cómo deducir un orden

Con dos ensayos en los que solo varía [A]:

m = ln(v2/v1) / ln([A]2/[A]1)

Supón que al pasar de 0,1 mol/L a 0,2 mol/L la velocidad medida se cuadruplica. La concentración se ha multiplicado por 2 y la velocidad por 4, así que el orden respecto de A es **2,00**.

En otro par de ensayos, pasar de 0,1 a 0,3 mol/L triplica también la velocidad: el orden es 1.

### Despejar la constante

Si ya conoces los órdenes, k sale de dividir la velocidad medida entre el producto de concentraciones. Por ejemplo, con [A] = 0,2, [B] = 0,1 y orden uno para cada reactivo, el producto es 0,02 y la velocidad medida en ese ensayo lleva a k = 0,60. Sus unidades cambian según el orden total, así que dedúcelas en cada problema en vez de memorizar una sola.

### El orden cero

Si m y n son 0, la velocidad coincide con k: con k = 0,05 se obtiene v = 0,05 sea cual sea la concentración introducida.

### Precauciones

En los modos de velocidad y de constante, los órdenes admitidos son enteros de 0 a 3. El cálculo del orden exige que las dos concentraciones sean distintas y que la temperatura y el resto de condiciones no cambien entre ensayos, porque k depende de la temperatura. La herramienta no propone mecanismos ni integra la ecuación para saber cuánto reactivo queda al cabo de un tiempo. Si tus datos experimentales dan un orden alejado de un entero, revisa las medidas y las hipótesis.
