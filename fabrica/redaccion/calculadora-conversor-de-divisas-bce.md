---
tema: calc-conversor-divisas-bce
titulo: Convertir divisas con el tipo de referencia del BCE
h1: Conversor de divisas con los tipos de referencia del BCE
titulo_seo: Conversor de divisas con tipos de referencia del BCE
descripcion: Convierte un importe entre dos divisas con el tipo de referencia que publica el Banco Central Europeo para la fecha elegida, con cruce a través del euro.
entradilla: Escribe el importe, elige la divisa de origen y la de destino y una fecha, y obtén el cambio calculado con el tipo oficial de referencia del BCE.
periodo_datos: 2026-12
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

El Banco Central Europeo publica cada día hábil un tipo de referencia para cada divisa expresado frente al euro. Esta calculadora los utiliza como base para pasar un importe de una moneda a otra en la fecha que indiques, sin recurrir a cotizaciones de ventanilla.

### El cruce a través del euro

El BCE no publica cambios directos entre, por ejemplo, la libra y el yen. Todos los tipos son «unidades de la divisa por 1 euro», así que la herramienta hace dos pasos: primero lleva el importe a euros dividiendo entre el tipo de origen y después lo multiplica por el tipo de destino. En una sola expresión: importe · tipo(destino) / tipo(origen). El euro vale siempre 1.

### Ejemplos con datos reales de la herramienta

- **100 EUR a USD** el 21 de diciembre de 2026: con un tipo de 1,07, el resultado es de **107,07**.
- **100 USD a EUR** en esa misma fecha vuelven a **93,40** euros.
- **250 GBP a JPY** con los tipos de mediados de diciembre: pasan primero a 298,87 euros (tipo de la libra, 0,84) y, con un yen a 172,87 por euro, acaban en **51.665,91 JPY**.
- **50.000 JPY a CHF** con tipos de noviembre: 286,78 euros intermedios y **264,50 CHF** finales.
- **500 CHF a EUR** sin indicar fecha, es decir, con el tipo más reciente: **538,97 €**.

### Qué verás en el resultado

Junto al importe convertido aparece el equivalente en euros, el tipo aplicado a cada divisa, la fecha efectiva del tipo y el cambio directo entre las dos monedas. Si pides cambiar una divisa por sí misma, como 1.000 USD a USD, obtienes la misma cantidad y un tipo de 1, aunque el paso intermedio sean 933,97 euros.

### Importes pequeños y grandes

La herramienta admite desde céntimos hasta millones. Con 0,01 SEK a NOK el resultado se redondea a 0,01; con un millón de rupias indias a wones surcoreanos, el cálculo llega a 14.158.707,27 KRW y el intermedio son 9.386,08 euros.

### Qué no es

Es una **referencia informativa**, no una oferta. Los bancos, las casas de cambio y las tarjetas aplican su propio tipo y comisiones, de modo que lo que recibas o pagues será distinto. Tampoco recoge las horas del día ni los festivos: si eliges un día sin publicación, se aplica el último tipo disponible.

Los tipos se redondean a dos decimales al mostrarse, aunque el cálculo interno conserva más precisión. Úsala para comparar presupuestos, contrastar facturas en divisa o hacerte una idea del orden de magnitud antes de viajar.
