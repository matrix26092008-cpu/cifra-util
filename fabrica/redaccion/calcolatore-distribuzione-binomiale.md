---
tema: calc-distribucion-binomial-it
titulo: Prove ripetute: quanti successi puoi aspettarti?
h1: Calcolatore distribuzione binomiale con valori cumulati
titulo_seo: Calcolatore di distribuzione binomiale: P(X = k) online
descripcion: Calcola la distribuzione binomiale: probabilità esatta di k successi, al massimo k e almeno k, media, varianza e deviazione standard, con il grafico a barre.
entradilla: Scrivi quante prove fai, la probabilità di successo e il valore di k che ti interessa: ottieni la probabilità puntuale, le cumulate e gli indici principali.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-22
---

La distribuzione binomiale descrive il numero di successi in una serie di prove identiche e indipendenti, ciascuna con due soli esiti. È lo schema delle prove di Bernoulli, che al liceo si incontra studiando dati e previsioni.

### Come si costruisce il calcolo

La formula è P(X = k) = C(n, k)·p^k·(1 − p)^(n − k). Puoi leggerla in tre passaggi:

- scegli in quali prove cadono i k successi, e i modi possibili sono C(n, k);
- moltiplica per p tante volte quanti sono i successi;
- moltiplica per 1 − p tante volte quanti sono gli insuccessi.

La media vale n·p e la varianza n·p·(1 − p). La deviazione standard è la radice quadrata della varianza e indica quanto i risultati si allontanano, di solito, dalla media.

### Un caso tutto svolto

Supponi di giocare quattro partite, con una probabilità di vittoria di 0,25 in ognuna. Quanto è probabile vincerne esattamente una?

Imposta n = 4, p = 0,25 e k = 1. Il risultato è circa 0,42. La probabilità di vincere al massimo una partita è 0,74, quella di vincerne almeno una è 0,68. In media ti aspetti 1,00 vittorie, con una varianza di 0,75.

Se vuoi sapere quanto è probabile non vincere mai, togli dall'unità il valore di «almeno una». Lo stesso trucco del complementare ti aiuta in molti esercizi.

### Che cosa succede agli estremi

Prova con p = 1, n = 5 e k = 3: la probabilità di ottenere esattamente tre successi è 0,00, perché riescono per forza tutte le prove. Infatti «al massimo 3» dà 0,00 e «almeno 3» dà 1,00, mentre la media è 5,00.

### Quando non usarla

Se peschi senza rimettere l'oggetto nel sacchetto, la probabilità cambia a ogni estrazione. Se un esito influenza il successivo, le prove non sono indipendenti. In entrambe le situazioni i numeri sarebbero ben calcolati ma riferiti a un altro esperimento.

Il calcolatore accetta solo un numero intero e positivo di prove, una probabilità compresa tra 0 e 1 (per tre casi su dieci scrivi 0,3) e un k che va da zero fino a n. Non esegue test di ipotesi né approssimazioni con la curva normale. Nel grafico a barre trovi evidenziato il valore scelto, così capisci subito se è un esito frequente oppure raro.
