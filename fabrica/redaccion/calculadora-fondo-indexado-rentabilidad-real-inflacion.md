---
tema: calc-fondo-indexado-rentabilidad-real
titulo: Qué valdrá hoy el dinero que acumule tu fondo indexado
h1: Calculadora de fondo indexado: rentabilidad real e inflación
titulo_seo: Calculadora de fondo indexado con rentabilidad real
descripcion: Calcula cuánto valdrá en euros de hoy el capital de tu fondo indexado con aportaciones mensuales, rentabilidad e inflación anuales y el tipo real exacto.
entradilla: Indica capital inicial, aportación mensual, rentabilidad, inflación y años, y verás el capital final y su equivalente en euros de hoy.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Ver crecer un saldo es agradable, pero lo que importa al jubilarte o al comprar una vivienda es lo que ese saldo permite adquirir. Esta calculadora enseña las dos caras: el dinero que alcanza el fondo y su valor descontando la subida de precios.

### Datos de entrada

1. **Capital inicial** que ya tienes invertido (puede ser cero).
2. **Aportación mensual**, también puede ser cero.
3. **Rentabilidad anual** esperada, que escribes tú.
4. **Inflación anual** esperada, que escribes tú.
5. **Años** que dejarás el dinero.

La herramienta no predice ninguna de las dos tasas: son hipótesis tuyas, y conviene probar varias.

### Cálculo paso a paso

La rentabilidad anual r se convierte en un tipo mensual equivalente: i = (1+r)^(1/12) − 1. Con N = 12 · años meses, el capital final es C0·(1+i)^N + A·((1+i)^N − 1)/i, donde A es la aportación; si i es 0, queda C0 + A·N. Ese capital se divide entre (1+inflación) elevado a los años y sale el valor en euros de hoy.

Además se muestran dos tipos reales. El **aproximado** resta: r − inflación. El **exacto** es (1+r)/(1+inflación) − 1. El Banco de España describe el tipo real como el nominal menos la inflación, y su ejemplo parte de un 5 % nominal con un 2 % de inflación.

### Ejemplo resuelto

Inviertes 10.000 € de una vez, sin aportaciones, durante 20 años, con una rentabilidad del 7 % y una inflación del 2,5 %. El capital final es de 38.696,84 €, pero equivale a 23.615,56 € de hoy. El tipo real aproximado es 4,50 % y el exacto, 4,39 %.

Otro caso mínimo: 100 € durante 1 año al 5 % con inflación del 2 %. Terminas con 105,00 € y, en euros de hoy, 102,94 €; tipo real aproximado 3,00 % y exacto 2,94 %.

### Cuándo se separan los dos tipos

Con tasas pequeñas apenas se distinguen. Con valores extremos, como rentabilidad del 100 % e inflación del 50 %, el aproximado marca 50,00 % y el exacto 33,33 %.

### Límites

- La rentabilidad y la inflación son constantes todos los años; en la realidad varían.
- Las aportaciones son iguales cada mes.
- No se descuentan comisiones del fondo, impuestos ni el efecto de cambiar de producto.
- No se garantiza ningún resultado: es un escenario para comparar hipótesis.
