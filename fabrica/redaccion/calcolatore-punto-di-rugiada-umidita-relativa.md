---
tema: calc-punto-rocio-humedad-it
titulo: Punto di rugiada e umidità relativa, uno dall'altra
h1: Punto di rugiada: calcolo da temperatura e umidità relativa
titulo_seo: Punto di rugiada e umidità relativa: calcolatore online
descripcion: Calcola il punto di rugiada da temperatura e umidità relativa, oppure ricava l'umidità dal punto di rugiada, con la formula di Magnus-Tetens.
entradilla: Scegli che cosa conosci, scrivi temperatura e umidità oppure temperatura e punto di rugiada, e il calcolatore completa il dato mancante.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Perché i vetri si appannano, una bottiglia fredda si copre di gocce o una parete d'inverno diventa umida? La risposta sta nel punto di rugiada: la temperatura alla quale l'aria, raffreddandosi, non riesce più a trattenere il suo vapore e comincia a condensarlo. Questo strumento ti permette di ricavarlo, o di fare il percorso opposto.

### Le due modalità

- Dai **temperatura e umidità relativa**: ottieni il punto di rugiada.
- Dai **temperatura e punto di rugiada**: ottieni l'umidità relativa.

In entrambi i casi vedi anche la pressione di vapore in ettopascal.

### La formula in chiaro

Si parte dalla pressione di vapore saturo, es(T) = 6,11 · 10^(7,5·T / (237,3 + T)), con T in °C. L'umidità relativa è il rapporto tra la pressione di vapore reale e quella satura, per 100. Per il punto di rugiada si inverte la relazione usando i logaritmi. Se hai la temperatura in °F, sottrai 32 e dividi per 1,8.

### Esempio svolto

Prendiamo **20 °C con umidità 50%**. La pressione di vapore risulta 11,69 hPa e il punto di rugiada **9,27 °C**: qualunque superficie più fredda di così si coprirà di condensa. Percorso inverso: 20 °C con punto di rugiada a 10 °C corrispondono a un'umidità del 52,52%.

### Altri scenari

- 25 °C e 100%: punto di rugiada pari a 25 °C, aria satura.
- 30 °C e 60%: 21,38 °C.
- 5 °C e 30%: -11,10 °C, quindi l'aria è piuttosto secca.
- -10 °C e 80%: -12,78 °C.
- 0 °C con punto di rugiada a -5 °C: umidità del 68,96%.
- 30 °C con rugiada a 20 °C: umidità al 55,11%.

### Limiti da conoscere

La relazione di Magnus-Tetens è un'approssimazione valida per le temperature che incontri nell'atmosfera di tutti i giorni; non è pensata per applicazioni industriali o per condizioni di pressione molto diverse dalla normale. Inoltre l'esito dipende dalla qualità del tuo termometro e del tuo igrometro: un piccolo errore in ingresso si riflette sul risultato.

Come regola pratica, più il punto di rugiada si avvicina alla temperatura dell'aria, più è probabile nebbia o condensa. Considera il valore un aiuto per capire l'ambiente, non una perizia sull'umidità di un edificio.
