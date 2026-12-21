---
tema: calc-indice-calor-it
titulo: Indice di calore: quanto caldo senti con l'umidità
h1: Indice di calore: calcola la temperatura percepita con il caldo
titulo_seo: Indice di calore: calcolo della temperatura percepita
descripcion: Calcola l'indice di calore dalla temperatura dell'aria e dall'umidità relativa con la regressione di Rothfusz e le correzioni del NWS statunitense.
entradilla: Inserisci temperatura in gradi Celsius e umidità relativa: ottieni la temperatura percepita, anche in Fahrenheit, e uno scarto rispetto al termometro.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

In una giornata afosa il termometro dice una cosa e il corpo ne racconta un'altra. Quando l'aria è molto umida il sudore evapora a fatica, la pelle non si raffredda come dovrebbe e il caldo sembra più forte. L'indice di calore traduce questo effetto in un numero confrontabile con la temperatura che leggi sul display.

### Che cosa devi scrivere

Bastano due valori: la temperatura dell'aria in °C e l'umidità relativa in percentuale. Il calcolatore converte in gradi Fahrenheit (°F = 1,8·°C + 32), applica l'equazione del servizio meteorologico statunitense e restituisce la temperatura percepita in °C e in °F.

### Come funziona il calcolo

Il cuore è la regressione di Rothfusz, un polinomio che mette in relazione temperatura e umidità. Il NWS ci affianca due correzioni, una per umidità molto bassa e una per umidità molto alta con temperature tra 80 e 87 °F. Quando il risultato scende sotto 80 °F si ripiega su una formula semplice, quella di Steadman. Come riscontro: 96 °F con il 65% di umidità danno 121 °F.

### Un esempio concreto

Con **35 °C e 50% di umidità** l'indice è **40,68 °C**, cioè 105,22 °F: più di cinque gradi sopra il termometro. Alzando l'umidità a 90% con 29 °C si arriva a 37,23 °C, mentre 30 °C e 70% bastano per 35,04 °C.

### Confronti utili

- 27 °C e 40% restituiscono 26,86 °C: l'umidità qui non pesa quasi nulla.
- 38 °C e 10% scendono a 34,73 °C, perché l'aria secca aiuta la traspirazione.
- 20 °C e 50% danno 19,36 °C, un valore calcolato con la formula semplice.
- 43 °C e 60% schizzano a 75,78 °C.

### Dove la stima perde valore

Il modello descrive una persona adulta all'ombra, con poco vento. Sotto il sole pieno, durante uno sforzo o con vestiti pesanti la sensazione può essere più alta. Nei casi estremi i numeri escono dal campo per cui la regressione è stata costruita: 50 °C con 100% di umidità producono 206,15 °C, che va letto come un valore fuori scala, non come una previsione.

Per questo compare anche l'indicatore «aplica_tabla»: se vale zero, il calcolo non rientra nell'area della tabella di riferimento e conviene diffidare del risultato.

Usa lo strumento per pianificare una gita, un allenamento o una giornata di lavoro all'aperto. Per allerte e avvisi ufficiali segui sempre le comunicazioni delle autorità della tua zona.
