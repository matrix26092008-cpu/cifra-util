---
tema: calc-regresion-lineal-it
titulo: Leggere la retta di regressione e il coefficiente r
h1: Calcolatrice di regressione lineare e correlazione
titulo_seo: Calcolatrice regressione lineare e correlazione online
descripcion: Inserisci coppie (x, y) e ottieni pendenza, intercetta, coefficiente di correlazione r, r quadrato e una stima per un nuovo x, con esempi spiegati.
entradilla: Dalle tue coppie di dati alla retta dei minimi quadrati, con un numero che dice quanto i punti le stanno vicini.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
Hai un elenco di misure appaiate, per esempio ore di studio e voti, e vuoi sapere se si muovono insieme. La regressione lineare traccia la retta y = a + b·x che rende minima la somma dei quadrati degli scarti verticali; la correlazione misura quanto quella descrizione è stretta.

### Come si calcola

Si parte dalle medie di x e di y. Sxx e Syy raccolgono i quadrati degli scarti dalle rispettive medie, Sxy i prodotti incrociati. Allora:

- pendenza b = Sxy / Sxx;
- intercetta a = media di y meno b per la media di x;
- r = Sxy / √(Sxx·Syy).

### Un esempio passo per passo

Con i punti (1, 2), (2, 4), (3, 5), (4, 4) e (5, 5) si ottiene una pendenza di 0,60 e un'intercetta di 2,20. La retta è quindi y = 2,20 + 0,60·x. Il coefficiente r vale 0,77 e il suo quadrato 0,60: la retta spiega circa sei decimi della variabilità di y. Per x = 6 la stima è 5,80.

### Il segno e la forza del legame

Quando tutti i punti stanno su una retta discendente, come (1, 10), (2, 8), (3, 6), (4, 4), la pendenza è -2,00 e r è -1,00. Con (-1, 1), (0, 0), (1, 1) invece r è 0,00: eppure un legame c'è, solo che ha forma di V. Ecco perché conviene sempre disegnare i punti.

Anche un valore alto può ingannare. Per (1, 1), (2, 4), (3, 9), (4, 16) r arriva a 0,98, ma i dati seguono i quadrati di x, e la retta ha intercetta -5,00.

### Cautele

Se tutte le y sono uguali, la retta è orizzontale e r non è definito. Se tutte le x coincidono, non si può nemmeno calcolare la pendenza. Una correlazione non dimostra una causa: una terza variabile può muovere entrambe. Infine, la previsione è più credibile per x compresi nell'intervallo osservato; spingersi molto oltre significa supporre che l'andamento non cambi mai, cosa che i dati da soli non possono garantire.
