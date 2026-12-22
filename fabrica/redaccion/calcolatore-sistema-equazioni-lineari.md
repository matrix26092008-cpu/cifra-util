---
tema: calc-sistema-ecuaciones-2x2-it
titulo: Sistemi lineari con Cramer: quando la soluzione c'è e quando no
h1: Sistema di equazioni lineari: calcolatore a due incognite
titulo_seo: Sistema di equazioni lineari in due incognite: calcolo
descripcion: Risolvi un sistema di due equazioni in due incognite o un'equazione di primo grado, con determinante e avviso se è impossibile o indeterminato.
entradilla: Scrivi i coefficienti e ottieni x e y con il metodo di Cramer, oppure scopri che il sistema è impossibile o indeterminato.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-22
---

Due condizioni, due quantità sconosciute: per trovarle entrambe devi far valere le due uguaglianze nello stesso momento. Il calcolatore parte dalla forma ordinata a1·x + b1·y = c1 e a2·x + b2·y = c2, quindi prima di inserire i numeri porta le incognite a sinistra e i termini noti a destra.

### Il determinante decide

Si calcola D = a1·b2 − a2·b1. Se è diverso da zero la soluzione è una sola: x = Dx/D e y = Dy/D, dove Dx e Dy si ottengono sostituendo nella matrice dei coefficienti la colonna dell'incognita cercata con quella dei termini noti.

### Un esempio con segni misti

Considera 3x + 4y = 2 e 5x − 2y = 12. Il determinante è 3·(−2) − 5·4 = **−26**. Per la prima incognita trovi Dx = 2·(−2) − 12·4 = −52, per la seconda Dy = 3·12 − 5·2 = 26. Dividendo, **x = 2** e **y = −1**.

La prova è immediata: nella prima equazione 3·2 + 4·(−1) restituisce 2, nella seconda 5·2 − 2·(−1) restituisce 12. Rifarla a mano è il modo più rapido per scovare un segno copiato male.

### Quando D vale zero

Le due rette hanno la stessa direzione. Possono essere distinte, e allora non si incontrano mai: con x + y = 1 e 2x + 2y = 5 il sistema è **impossibile**. Oppure possono coincidere: con x + y = 1 e 2x + 2y = 2 la seconda equazione ripete la prima e il sistema è **indeterminato**, con infinite coppie valide.

### Anche una sola equazione

La seconda modalità risolve a·x + b = c. Con 2x + 3 = 11 ottieni x = 4. Se a è zero, l'incognita sparisce: 0·x + 5 = 5 è vera per qualsiasi valore, mentre 0·x + 5 = 7 non è vera per nessuno.

### Limiti

- Solo equazioni di primo grado: niente termini come x², xy o radici dell'incognita.
- Non gestisce sistemi con tre o più incognite.
- Le frazioni vanno inserite in forma decimale, e un decimale periodico troncato introduce una piccola approssimazione.
- La pagina non mostra il metodo di sostituzione né quello di riduzione: se il compito li richiede, usa il risultato solo come controllo.
- Con coefficienti quasi proporzionali, una minima modifica dei dati può spostare molto il punto di incontro.
