---
tema: calc-combinatoria-it
titulo: Disposizioni o combinazioni? Come scegliere la formula giusta
h1: Calcolo combinatorio online: permutazioni e combinazioni
titulo_seo: Calcolo combinatorio online: permutazioni e combinazioni
descripcion: Calcola fattoriali, permutazioni, disposizioni e combinazioni, semplici o con ripetizione. Esempi svolti con le carte da gioco e spiegazione delle formule.
entradilla: Seleziona il tipo di conteggio, inserisci n e k e leggi quanti casi possibili ci sono, con il calcolo scritto per esteso.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-21
---

Quante mani di 5 carte si possono ricevere da un mazzo francese di 52? Elencarle una per una è impensabile: serve il calcolo combinatorio, cioè l'insieme delle tecniche per contare senza scrivere tutti i casi.

### Partiamo dalle carte

In una mano non conta l'ordine con cui ti arrivano le carte, e la stessa carta non può comparire due volte. Si tratta quindi di combinazioni semplici:

C = n!/(k!·(n − k)!)

Con n = 52 e k = 5 il calcolatore risponde 2.598.960. Se invece distinguessi tra la prima carta, la seconda e così via, passeresti alle disposizioni e il numero crescerebbe moltissimo.

### Le altre situazioni

- **Permutazioni** (P = n!): in quanti modi metti in fila tutti gli elementi. Con 5 libri su uno scaffale le possibilità sono 120.
- **Disposizioni semplici** (V = n!/(n − k)!): scegli k oggetti su n assegnando a ciascuno un posto preciso. Per un podio con 10 atleti si ottengono 720 esiti.
- **Disposizioni con ripetizione** (n^k): ogni posizione può ripetere lo stesso simbolo. Una sequenza di 8 bit, dove ogni bit vale 0 oppure 1, ammette 256 configurazioni.
- **Combinazioni con ripetizione**, (n + k − 1)!/(k!·(n − 1)!): componi un gruppo potendo prendere più volte lo stesso tipo. Scegliendo 3 palline di gelato tra 4 gusti hai 20 coppette diverse.

### Due domande per non sbagliare

Chiediti prima se scambiando due elementi ottieni un caso nuovo, poi se un elemento già preso può tornare disponibile. Le risposte individuano una sola formula della lista. Attenzione ai nomi: nei testi scolastici italiani si distingue tra disposizioni e permutazioni, mentre nel linguaggio comune si dice «combinazione» anche per il codice di un lucchetto, dove invece l'ordine conta eccome.

### Cosa trovi sotto il risultato

La pagina riporta il calcolo con i fattoriali, il numero di cifre del risultato e una tabella che confronta i cinque conteggi per gli stessi valori di n e k. È un modo rapido per capire quanto incide ogni ipotesi.

### Dove si ferma

Sono ammessi soltanto numeri interi non negativi. Senza ripetizione, k non può essere maggiore di n; con ripetizione, n deve valere almeno 1. I valori troppo grandi vengono rifiutati e i risultati molto lunghi compaiono in notazione scientifica. I problemi con vincoli particolari, per esempio due persone che non vogliono stare vicine, vanno scomposti a mano in casi più semplici, da sommare o moltiplicare.
