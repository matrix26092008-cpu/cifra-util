---
tema: calc-recta-dos-puntos-it
titulo: Coefficiente angolare e intercetta partendo da due punti
h1: Calcolatore della retta per due punti: equazione e grafico
titulo_seo: Retta per due punti: calcolatore di equazione e grafico
descripcion: Scrivi le coordinate di due punti del piano cartesiano: trovi l'equazione della retta, il coefficiente angolare, l'intercetta e il punto sull'asse x.
entradilla: Hai due punti e ti serve la retta che li unisce? Il calcolatore ne ricava l'equazione in forma esplicita e la disegna.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-22
---

Nel piano cartesiano la forma esplicita y = m·x + n racconta due cose: con quale inclinazione sale o scende la retta, e a quale altezza attraversa l'asse verticale. Per ottenerle ti bastano le coordinate di due punti con ascisse diverse.

### Il procedimento

1. Calcoli il coefficiente angolare come rapporto tra le differenze: m = (y2 − y1)/(x2 − x1).
2. Ricavi l'intercetta sostituendo il primo punto: n = y1 − m·x1.
3. Se m non è nullo, trovi l'intersezione con l'asse x ponendo y = 0, cioè x = −n/m.

### Un esempio con coordinate decimali

Scegli P1 = (2,5; 1,5) e P2 = (4,5; −2,5). La differenza delle ordinate è negativa, quella delle ascisse vale 2, e il coefficiente angolare risulta **−2**: a ogni passo verso destra la retta scende di due unità. L'intercetta è **6,5**, quindi l'equazione è y = −2x + 6,5. L'asse delle ascisse viene incontrato in x = **3,25**.

Per verificare il lavoro sostituisci il secondo punto, che nel calcolo di n non hai usato: con x = 4,5 devi ritrovare y = −2,5. È un controllo che richiede pochi secondi e scopre quasi tutti gli errori di segno.

### Leggere il segno

Se m è positivo la retta è crescente, se è negativo è decrescente. Con i punti (0, 1) e (2, 5) ottieni y = 2x + 1, che taglia l'asse x in −0,5. Quando le due ordinate coincidono, per esempio in (1, 5) e (7, 5), la retta è orizzontale, m vale 0 e l'equazione diventa semplicemente y = 5.

L'ordine dei punti non conta: invertendoli cambiano di segno sia il numeratore sia il denominatore e il rapporto resta lo stesso. Con (3, 8) e (1, 2) esce infatti y = 3x − 1.

### Che cosa resta fuori

Una retta verticale, con la stessa ascissa nei due punti, si scrive x = costante e non ha coefficiente angolare: in quel caso compare un messaggio. Il calcolatore non fornisce la forma implicita ax + by + c = 0, né rette parallele o perpendicolari, né la distanza tra i punti. I decimali sono arrotondati, per cui nei compiti in classe conviene lasciare i risultati periodici sotto forma di frazione.
