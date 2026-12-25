---
tema: calc-redondeo
titulo: Redondear a decimales o cifras significativas y medir el error
h1: Calculadora de redondeo y cifras significativas con error
titulo_seo: Redondeo y cifras significativas: calculadora con error
descripcion: Redondea un número a los decimales o cifras significativas que elijas y consulta el error absoluto, el relativo y la cota del redondeo, con ejemplos.
entradilla: Elige cuántos decimales o cifras significativas quieres conservar y la calculadora te dirá además cuánto te has alejado del valor original.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Redondear es sustituir un número por otro más manejable. No es gratis: siempre conviene saber cuánto se pierde, y por eso en 3.º de ESO el redondeo va unido al concepto de error.

### La regla aplicada

Se fija la posición que se va a conservar. Si la primera cifra descartada es 5 o mayor, se sube una unidad en valor absoluto; si es menor, se deja igual. Después:

- error absoluto = |redondeado − original|
- error relativo = error absoluto ÷ |original|
- cota = media unidad de la posición conservada

### Decimales frente a cifras significativas

Con **decimales** cuentas a partir de la coma. Con **cifras significativas** cuentas desde la primera cifra distinta de cero, esté donde esté.

Por ejemplo, 5,0300 a 4 cifras significativas se escribe 5,030: el cero final informa de la precisión aunque el valor sea 5,03, y el error es nulo.

Al redondear a 2 significativas un entero de cinco cifras puedes llegar a 12.000 con un error absoluto de 345, un error relativo de 0,03 y una cota de 500. El error real queda dentro de la cota, como debe ocurrir.

### Negativos y empates

El número menos dos y medio, sin decimales, pasa a -3: se aleja del cero porque la regla actúa sobre el valor absoluto. El error absoluto es 0,50, el máximo posible para esa posición.

### Matices

Con el cero como dato, el error relativo no tiene valor, porque habría que dividir entre cero. En los resultados muy pequeños, la notación científica muestra mejor las cifras conservadas que una presentación con dos decimales.

Evita redondear en pasos sucesivos o en mitad de un cálculo largo: arrastra todos los dígitos y redondea solo la respuesta final. Ten presente, además, que la herramienta no decide cuántas cifras son razonables; eso lo marca la precisión del instrumento con el que mediste.
