---
tema: calc-poligono-regular-it
titulo: Angoli, apotema e area a partire da lati e misura
h1: Poligono regolare: calcola angoli, apotema, raggio e area
titulo_seo: Calcolatore poligono regolare: apotema, area e angoli
descripcion: Inserisci numero di lati e lunghezza: trovi angolo interno, esterno e al centro, somma degli angoli, perimetro, apotema, raggio e area del poligono.
entradilla: Bastano due dati, quanti lati ha la figura e quanto è lungo ciascuno, per avere tutte le misure di un poligono con lati e angoli uguali.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

In un poligono regolare tutto è simmetrico: i lati hanno la stessa lunghezza, gli angoli la stessa ampiezza e i vertici stanno su una circonferenza. Per questo il numero di lati n e la misura l di un lato bastano a ricostruire il resto.

### Gli angoli dipendono solo da n

Ingrandire la figura non cambia la sua forma. Le formule sono:

- angolo interno: (n − 2)·180°/n;
- angolo esterno e angolo al centro: 360°/n;
- somma degli angoli interni: (n − 2)·180°.

Nel triangolo equilatero l'angolo interno è di 60,00° e quello esterno di 120,00°. Nell'ottagono salgono a 135,00° e scendono a 45,00°.

### Le misure lineari dipendono anche dal lato

Il perimetro è n·l. L'apotema, cioè la distanza tra il centro e il punto medio di un lato, si ottiene con l/(2·tan(π/n)); il raggio della circonferenza circoscritta con l/(2·sen(π/n)). L'area è il perimetro per l'apotema diviso 2.

### Esempio: un esagono di lato 10

Con 6 lati lunghi 10 unità l'angolo interno è di 120,00° e la somma degli angoli di 720,00°. Il perimetro vale 60,00, l'apotema 8,66 e il raggio 10,00: nell'esagono il raggio coincide con il lato, perché la figura si scompone in 6 triangoli equilateri. L'area risulta **259,81** unità quadrate.

### Un controllo sul quadrato

Con lato 5 l'area è 25,00 e il perimetro 20,00; l'apotema, pari a 2,50, è metà del lato. Se i tuoi calcoli a mano non danno questi valori, probabilmente hai scambiato apotema e raggio, che qui misura 3,54.

### A che cosa fare attenzione

Il lato 1 mostra bene come crescono le figure quando aumentano i vertici: l'area passa da 1,72 nel pentagono a 4,83 nell'ottagono e a 11,20 nel dodecagono.

Le unità di uscita seguono quelle di ingresso: se scrivi il lato in centimetri, perimetro, apotema e raggio sono in centimetri e l'area in centimetri quadrati. Lo strumento non vale per poligoni irregolari, nemmeno se equilateri: un rombo ha quattro lati uguali ma angoli diversi, e le formule dell'apotema non si applicano. Servono almeno 3 lati, e i valori con molte cifre decimali vengono arrotondati a due, per cui ricalcolare l'area dall'apotema arrotondato può dare uno scarto di qualche centesimo.
