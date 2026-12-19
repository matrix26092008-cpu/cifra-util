---
tema: calc-descuentos-sucesivos
titulo: Descuentos y recargos sucesivos: por qué los porcentajes no se suman
h1: Calculadora de descuentos sucesivos y recargos paso a paso
titulo_seo: Calculadora de descuentos sucesivos y recargos en cadena
descripcion: Calcula el precio final tras hasta cuatro descuentos o recargos seguidos, con el desglose de cada paso y la comparación con el error de sumar porcentajes.
entradilla: Parte de un precio inicial y añade hasta cuatro pasos, cada uno un descuento o un recargo. Verás el precio tras cada paso y cuánto cambia el total.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-19
---

«20 % de descuento y, encima, otro 10 % por ser socio». Parece que se suma un 30 %, pero no es así. Cuando varios porcentajes se aplican uno detrás de otro, cada uno actúa sobre el precio que dejó el anterior, y el resultado final se aleja de la suma. Esta calculadora lo hace paso a paso.

### Qué puedes introducir

Un **precio inicial** y hasta **cuatro pasos**. Cada paso es un descuento o un recargo y lleva su porcentaje. Puedes mezclarlos en el orden que quieras: un recargo seguido de un descuento, dos descuentos, tres recargos y un descuento, etc.

### Cómo se calcula

El precio tras cada paso es el del paso anterior multiplicado por un coeficiente. En un **descuento**, el coeficiente es uno menos el porcentaje dividido entre 100. En un **recargo**, es uno más ese cociente. Al encadenar varios pasos, se multiplican esos coeficientes entre sí. La variación total es el precio final dividido entre el inicial, menos uno, por cien.

La herramienta muestra la lista de precios intermedios, de modo que puedes seguir cada operación y localizar dónde sube o baja más.

### Por qué no basta con sumar

Esta es la idea que recoge el Manual básico de estadística del INE, en su capítulo sobre porcentajes: el cambio porcentual se mide respecto a una base, y cuando hay cambios sucesivos esa base cambia en cada paso. Por eso **no deben sumarse los porcentajes**: hay que multiplicar los índices de variación. La calculadora enseña, junto al resultado correcto, lo que saldría si se sumaran los porcentajes, para que veas el tamaño del error.

Dos consecuencias llaman la atención:

- Un descuento y un recargo del mismo porcentaje **no se anulan**: el precio acaba algo por debajo del de partida, porque el recargo se aplica sobre una cantidad ya reducida, o al revés.
- El **orden** de los pasos no altera el precio final, porque multiplicar es conmutativo, aunque sí cambia los precios intermedios.

### Cómo leer el resultado

El número principal es el precio final. Debajo verás la diferencia respecto al inicial, la variación en porcentaje, la suma simple de los porcentajes y el precio al que llevaría ese cálculo erróneo.

### Límites

- No incluye impuestos ni gastos de envío: trabaja solo con el precio que escribes.
- El máximo es de cuatro pasos. Para más, calcula en dos tandas usando el resultado de la primera como precio inicial.
- Los porcentajes se aplican siempre sobre el precio del paso anterior, no sobre el original.
- Los importes se redondean para mostrarlos, y puede haber diferencias de un céntimo respecto a una cuenta hecha a mano.
