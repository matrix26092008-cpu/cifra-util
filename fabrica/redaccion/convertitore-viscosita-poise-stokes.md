---
tema: calc-conversor-viscosidad-it
titulo: Poise e stokes: a ogni grandezza le sue unità
h1: Convertitore di viscosità: poise, stokes e unità SI
titulo_seo: Convertitore viscosità: poise, stokes, Pa·s e centistokes
descripcion: Trasforma la viscosità dinamica tra Pa·s, poise e centipoise o quella cinematica tra m²/s, stokes e centistokes, comprese le unità in libbre e piedi.
entradilla: Prima di convertire, guarda di quale viscosità si tratta: le unità dinamiche e quelle cinematiche non si scambiano tra loro.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

### Quale viscosità hai davanti

Se il dato è in Pa·s, mPa·s, poise, centipoise, lb/(ft·s) o lbf·s/ft², è una viscosità **dinamica**. Se è in m²/s, mm²/s, stokes, centistokes o ft²/s, è **cinematica**. Il legame tra le due passa per la densità del fluido, che questo strumento non richiede: per questo non propone conversioni incrociate.

### La formula

Il calcolo è **risultato = valore × fattore dell’unità di partenza ÷ fattore dell’unità di arrivo**, sempre dentro la stessa grandezza.

### Esempi dinamici

| Ingresso | Uscita |
|---|---|
| 1 P | 100,00 mPa·s (0,10 Pa·s) |
| 1 cP | 1,00 mPa·s (0,01 P) |
| 1 Pa·s | 10,00 P (1.000,00 cP) |
| 1 lb/(ft·s) | 1,49 Pa·s |
| 1 lbf·s/ft² | 47,88 Pa·s |

Le ultime due righe mostrano perché la distinzione tra libbra massa e libbra forza conta: 1 lbf·s/ft² equivale a 32,17 lb/(ft·s).

### Esempi cinematici

Uno stokes vale 100,00 mm²/s, cioè 100,00 cSt. Se lo chiedi in m²/s, sullo schermo compare 0,00 per effetto dell’arrotondamento a due decimali, non perché il valore sia nullo.

All’opposto, 1 ft²/s corrisponde a 92.903,04 cSt, ovvero 929,03 St. Controlla quindi l’ordine di grandezza quando leggi un catalogo in unità anglosassoni.

### Cosa tenere presente

La viscosità di un fluido cambia con la temperatura. La conversione lascia invariata la condizione a cui il valore è stato misurato: annotala accanto al risultato. Il convertitore non ricava la densità, non corregge il dato per un’altra temperatura e non interpreta le scale basate sul tempo di efflusso da un foro.

Per i liquidi il cui comportamento dipende dalla velocità di deformazione, come accade con i fluidi non newtoniani, un unico numero descrive solo le condizioni della prova. Un ingresso pari a zero restituisce 0,00: è un controllo formale, senza significato fisico particolare. In caso di dubbio sull’unità di un documento, cerca il simbolo completo e non soltanto il nome abbreviato, perché centipoise e centistokes si confondono facilmente.
