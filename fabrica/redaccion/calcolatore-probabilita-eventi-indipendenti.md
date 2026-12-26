---
tema: calc-probabilidad-laplace-it
titulo: Due eventi indipendenti: tutte le combinazioni possibili
h1: Probabilità di eventi indipendenti: unione e intersezione
titulo_seo: Calcolo della probabilità di due eventi indipendenti
descripcion: Indica casi favorevoli e possibili di due eventi indipendenti e ricava complementare, unione e intersezione, con dadi e carte spiegati passo per passo.
entradilla: Parti dai casi favorevoli e da quelli possibili di ciascun evento: il resto, dall’unione all’evento contrario, viene di conseguenza.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Lanci un dado e una moneta. L’esito dell’uno non sposta di un millimetro le possibilità dell’altra: è questo che rende due eventi indipendenti e permette di moltiplicare le loro probabilità.

### Il punto di partenza

Per ogni singolo evento vale il rapporto classico, casi favorevoli diviso casi possibili, purché tutti gli esiti siano ugualmente probabili. Chiama A l’evento «il dado mostra una delle due facce che hai scelto» (2 casi su 6, cioè 33,33 per cento) e B l’evento «esce testa» (1 su 2, cioè 50,00).

- Intersezione, entrambi: si moltiplica, 16,67 per cento.
- Unione, almeno uno: si sommano le due probabilità e si toglie l’intersezione, **66,67** per cento.
- Nessuno dei due: 33,33 per cento.
- Uno soltanto: 50,00 per cento.

L’intersezione si sottrae perché, sommando A e B, il caso in cui accadono insieme viene contato due volte.

### L’evento contrario

La probabilità che A non avvenga è il resto fino a 100: con A al 33,33 ottieni 66,67. Se A è certo, come 6 casi su 6, il contrario vale 0,00 e l’unione arriva a 100,00 qualunque sia B. Se invece A è impossibile, l’unione coincide con la probabilità di B.

### Carte e dadi

Con 13 casi favorevoli su 52 per il primo evento e 4 su 52 per il secondo, considerati in prove separate, l’intersezione è 1,92 per cento. Per due dadi, chiedendo una faccia precisa su ciascuno, la probabilità che almeno uno la mostri è 30,56, mentre quella di vederla su entrambi è 2,78.

### Quando non usarlo

La regola del prodotto cade se il primo risultato modifica il secondo. Il caso tipico è pescare due carte senza rimettere la prima nel mazzo: i casi possibili cambiano e serve la probabilità condizionata, che questo strumento non calcola. Nemmeno due eventi incompatibili, che non possono verificarsi insieme, sono indipendenti (salvo che uno dei due sia impossibile): per loro l’intersezione è zero.

Controlla anche i dati inseriti: i casi favorevoli non possono superare quelli possibili.
