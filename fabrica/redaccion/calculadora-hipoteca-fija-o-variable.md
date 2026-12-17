---
tema: calc-hipoteca-fija-vs-variable
titulo: Hipoteca fija o variable: compara cuotas y Euríbor de equilibrio
h1: Hipoteca fija o variable: calculadora para comparar la cuota
titulo_seo: Hipoteca fija o variable: calculadora de cuota y Euríbor
descripcion: Compara la cuota de una hipoteca a tipo fijo con la de una variable (Euríbor + diferencial) y averigua con qué Euríbor las dos cuotas se igualarían.
entradilla: Escribe capital, plazo, tipo fijo, Euríbor y diferencial: verás las dos cuotas mensuales, lo que cambia al final del préstamo y el Euríbor que las iguala.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.5, Anthropic) a partir del encargo de la estación 5
fecha: 2026-12-17
---

Quien firma una hipoteca se enfrenta pronto a la misma duda: ¿tipo fijo o variable? Según el Banco de España, en la fija el tipo y, por tanto, la cuota mensual permanecen iguales durante toda la vida del préstamo, y en la variable el tipo se revisa normalmente de forma anual o semestral. Esta calculadora no predice el futuro: pone las dos opciones en la misma cuenta, con el mismo capital y plazo, para que veas qué Euríbor haría que no importase cuál elegir.

### Cómo se calcula

El tipo variable es la suma del Euríbor y del diferencial que pacte tu entidad. Para cada tipo, el interés mensual es i = tipo / 100 / 12, los meses son n = años × 12 y la cuota sale del sistema francés (cuotas iguales, pagos mensuales):

**cuota = capital × i / (1 − (1 + i)^−n)**

Si el tipo es cero, la cuota es simplemente el capital entre los meses. La calculadora aplica esa fórmula dos veces y resta: diferencia = cuota variable − cuota fija. El Euríbor que escribes se supone **constante** durante todo el plazo.

### El Euríbor de equilibrio

Como el capital y el plazo son los mismos, las dos cuotas coinciden si y solo si coinciden los tipos. De ahí sale el dato más útil: **Euríbor de equilibrio = tipo fijo − diferencial**. Si el Euríbor real se mantiene por debajo, gana la variable; por encima, gana la fija.

### Ejemplos con números

- **150.000 € a 25 años**, fijo al 3 %, Euríbor del 2,5 % y diferencial del 1 %: el tipo variable es del 3,5 %. Cuota fija, 711,32 €; variable, 750,94 €. Son 39,62 € más al mes, unos 11.885,52 € en total. El equilibrio está en un Euríbor del 2 %.
- **100.000 € a 20 años**, fijo al 3,5 %, Euríbor del 1,5 % y diferencial del 1 %: la variable sale al 2,5 %. Cuotas de 579,96 € (fija) y 529,90 € (variable). La diferencia es de −50,06 al mes, es decir, la variable ahorra 12.013,64 € si el Euríbor no se mueve.
- **90.000 € a 10 años**, fijo al 4 % y Euríbor de −0,5 % con diferencial del 1 %: la variable queda en el 0,5 %. Cuota fija, 911,21 €; variable, 769,06 €.
- **120.000 € a 15 años**, fijo al 2 %, Euríbor a 0 y diferencial del 2 %: tipos iguales, cuotas iguales de 772,21 € y equilibrio en 0.

### Límites

- Un Euríbor constante es una hipótesis de trabajo, no una previsión: en la realidad la cuota variable cambia en cada revisión.
- La calculadora no incluye comisiones, seguros vinculados, bonificaciones ni gastos de formalización.
- No considera amortizaciones anticipadas ni que el plazo o el capital pendiente varíen.
- Compara solo la cuota; para decidir también cuenta cuánta variación de cuota podrías soportar. Consulta con tu entidad o con el Portal del Cliente Bancario antes de firmar.
