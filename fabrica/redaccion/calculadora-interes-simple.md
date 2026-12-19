---
tema: calc-interes-simple
titulo: Interés simple: cómo se calculan los intereses sobre el capital
h1: Calculadora de interés simple: interés anual, total y capital final
titulo_seo: Calculadora de interés simple: intereses y capital final
descripcion: Calcula el interés de cada año, el interés total y el capital final de una inversión o un préstamo a interés simple, para un número de años completos.
entradilla: Indica el capital inicial, el tipo de interés anual y los años. La calculadora te dice cuánto se genera cada año, cuánto en total y cuánto tendrías al final.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-19
---

Hay dos formas básicas de contar los intereses de un dinero a lo largo del tiempo. En el interés compuesto, lo que ya has ganado también genera intereses. En el **interés simple**, no: los intereses se calculan siempre sobre el capital del principio y no se suman a él. Esta calculadora trabaja con esa segunda modalidad.

### Datos de entrada

- El **capital inicial**, en euros.
- El **tipo de interés nominal anual**, en porcentaje.
- El número de **años completos**.

### Fórmulas

El interés de cada año es el capital multiplicado por el tipo y dividido entre 100. Como los intereses no se acumulan al capital, esa cantidad es **siempre la misma**, año tras año. El interés total es esa cifra anual multiplicada por el número de años. El capital final es el capital inicial más el interés total.

Las fuentes oficiales dan la definición y ejemplos con periodos anuales: el Portal del Cliente Bancario del Banco de España explica que en operaciones a interés simple los intereses no se suman al capital, y Finanzas para Todos, la iniciativa de la CNMV y el Banco de España, indica que los intereses se calculan solo sobre el capital invertido al inicio y que el interés de cada periodo es siempre el mismo. Las fórmulas de arriba son la consecuencia aritmética de esa definición.

### Cómo leer el resultado

La herramienta muestra tres cifras: lo que se genera cada año, lo que suman todos los años y el capital final. Si pasas de un año a otro, el interés anual no cambia, y el capital final crece en línea recta. Esta es la gran diferencia visual con el interés compuesto, donde la progresión se va acelerando.

### Cuándo se usa

El interés simple aparece en operaciones de corta duración, en ejercicios de matemáticas financieras y en contratos en los que se paga el interés periódicamente en lugar de acumularlo. Sirve también como referencia para comparar: calcular el mismo supuesto a interés simple y a compuesto deja ver cuánto pesa el efecto de acumular intereses.

### Límites

- Solo admite **años completos**. No calcula fracciones de año ni periodos en meses o días.
- El tipo es **nominal anual** y se aplica tal cual: no tiene en cuenta comisiones, gastos ni la TAE.
- No incluye impuestos sobre los intereses ni retenciones.
- Es una operación aritmética, no una previsión de lo que ofrecerá ningún producto bancario real.
- Los importes se muestran redondeados al céntimo.
