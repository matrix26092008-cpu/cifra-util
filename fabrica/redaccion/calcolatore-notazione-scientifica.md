---
tema: calc-notacion-cientifica-it
titulo: Numeri molto grandi o molto piccoli in notazione scientifica
h1: Calcolatore di notazione scientifica con cifre significative
titulo_seo: Notazione scientifica: calcolatore e cifre significative
descripcion: Scrivi un numero in notazione scientifica o ricava il numero decimale da mantissa ed esponente, e scopri quante cifre significative contiene, con esempi svolti.
entradilla: Inserisci un numero decimale oppure una mantissa con il suo esponente di 10: il calcolatore fa la conversione nei due sensi e conta le cifre significative.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Scrivere un numero come mantissa per una potenza di 10 serve a leggere subito l'ordine di grandezza senza contare gli zeri. Con questo strumento puoi andare dal numero decimale alla forma scientifica e, volendo, fare il percorso inverso.

### La regola

Un numero x si scrive come m · 10 elevato a k, con m compresa tra 1 e 10 in valore assoluto e k intero relativo. L'esponente k è la parte intera inferiore del logaritmo in base 10 del valore assoluto di x; la mantissa m è x diviso 10 elevato a k. Le cifre che restano nella mantissa sono le cifre significative: il calcolatore ne mostra il numero.

Nelle Indicazioni nazionali per il primo ciclo (DM 254/2012) tra gli obiettivi di matematica compare l'espressione di misure con le potenze del 10 e le cifre significative: è proprio il ragionamento che qui viene automatizzato.

### Esempi svolti

- **45.000** diventa 4,5 · 10 alla 4: esponente 4, mantissa 4,5, due cifre significative.
- **300.000.000** diventa 3 · 10 alla 8, con una sola cifra significativa.
- **7.000.000.000** diventa 7 · 10 alla 9.
- **-602.200.000.000.000.000.000.000** ha esponente 23 e mantissa -6,02, con quattro cifre significative.
- **9,99** resta com'è: esponente 0 e tre cifre significative.
- **10** dà mantissa 1 ed esponente 1; **1** dà esponente 0.

### Dal formato scientifico al numero

Nella seconda modalità fornisci mantissa ed esponente. Con 45 ed esponente 3 ottieni 45.000,00, e lo strumento ti mostra anche la forma normalizzata 4,5 · 10 alla 4. Con 0,5 ed esponente 2 ottieni 50,00, cioè 5 · 10 alla 1. Con -3,2 ed esponente 5 ottieni -320.000,00. Con 2,5 ed esponente 0 resti su 2,50. Infine 4,5 ed esponente -4 produce un numero così piccolo che, con due soli decimali visibili, appare come 0,00; l'esponente -4 resta però visibile nel risultato.

### Limiti da conoscere

- Lo zero non ha una forma scientifica, perché non ha logaritmo.
- Gli zeri finali di un intero come 45.000 non sono considerati significativi: se lo erano, scrivi il numero con la sua mantissa.
- I numeri con moltissime cifre sono memorizzati con precisione finita, quindi le ultime cifre possono non essere affidabili.
- Lo strumento non arrotonda a un numero di cifre scelto da te e non calcola l'incertezza di una misura.
