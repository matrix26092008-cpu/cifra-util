---
tema: calc-euribor-revision-hipoteca
titulo: Cuánto sube o baja tu cuota con la revisión del euríbor
h1: Calculadora de revisión de hipoteca con el euríbor
titulo_seo: Calculadora de revisión de hipoteca variable con euríbor
descripcion: Calcula la nueva cuota mensual de tu hipoteca variable con el euríbor a 12 meses de cada mes más tu diferencial, el capital pendiente y el plazo que queda.
entradilla: Indica el capital pendiente, los años que quedan, el diferencial y el mes de referencia, y verás la nueva cuota y cuánto pagarás hasta el final.
periodo_datos: 2026-11
redactado_por: IA (Claude Sonnet, Anthropic) a partir del encargo de la estación 5
fecha: 2026-12-16
---

Si tu hipoteca es de tipo variable, cada revisión recalcula lo que pagas al mes. Esta calculadora reproduce ese cálculo con el euríbor a 12 meses del mes que elijas, tomado como media mensual de la serie del Banco de España, y con el diferencial que figura en tu contrato.

### Cómo se calcula

Primero se obtiene el tipo aplicable: **euríbor más diferencial**. Después se pasa a tipo mensual dividiéndolo entre 100 y entre 12; llamémoslo i. Con n, los meses que te quedan, la cuota es:

cuota = capital pendiente · i / (1 − (1 + i)^−n)

Es el sistema de amortización francés, con cuota constante hasta la siguiente revisión. Si el tipo resultara exactamente cero, la cuota es el capital dividido entre los meses. El método sigue el que explica el Banco de España en su portal del cliente bancario.

### Ejemplo resuelto

Con 150.000 € de capital pendiente, 25 años por delante y un diferencial de 1,0, tomando noviembre de 2026: el euríbor es 3,31, de modo que el tipo es **4,31**. Quedan 300 meses y la cuota resulta de **817,99 €**. Hasta el final pagarías 245.397,59 € en total.

Otro caso: 90.000 € pendientes, 15 años, diferencial de 0,8 y referencia de junio de 2025. El euríbor era 2,08 y el tipo 2,88, con 180 meses por delante. La nueva cuota es de **616,39 €**; si pagabas 600 €, son 16,39 € más cada mes.

### Cuando el euríbor es negativo

El diferencial compensa un euríbor por debajo de cero. Con 200.000 €, 30 años y un diferencial de 0,5 en diciembre de 2021, el euríbor fue -0,50 y el tipo quedó prácticamente en cero. La cuota, de 555,39 €, es casi solo devolución de capital. Si el tipo es cero, como en 120.000 € a 10 años, la cuota es 1000,00 € justos.

### Límites

- La herramienta supone que el diferencial es fijo y que no hay bonificaciones, suelo ni techo en el contrato; si tu escritura los incluye, la cuota real puede ser distinta.
- Solo usa la media mensual del euríbor a 12 meses. Tu banco puede aplicar otro índice o un valor de un día concreto, y revisar cada 6 o 12 meses según el contrato.
- No incluye seguros vinculados, comisiones ni gastos.
- Supone que no haces amortizaciones anticipadas.
- Es una simulación orientativa: la cifra definitiva es la que te comunica tu entidad en la notificación de revisión.

Compara varios meses de referencia para ver cómo se mueve la cuota con el índice, y ten a mano la escritura para introducir el diferencial exacto.
