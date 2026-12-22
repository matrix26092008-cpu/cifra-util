---
tema: calc-resolver-triangulo-it
titulo: Risolvere un triangolo: quali dati servono e quale teorema usare
h1: Risoluzione dei triangoli: calcolatore di lati, angoli e area
titulo_seo: Risoluzione dei triangoli online: lati, angoli e area
descripcion: Risolvi triangoli rettangoli e qualsiasi con seni, coseno e tangente: inserisci i dati noti e ottieni lati mancanti, angoli, perimetro e area.
entradilla: Scegli che cosa conosci del triangolo, tra lati e angoli, e il calcolatore ricava il resto, segnalandoti anche quando le figure possibili sono due.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-22
---

Nel compito di trigonometria il problema raramente è fare i conti: è capire da dove cominciare. La scelta del teorema dipende da quali elementi conosci, e la pagina ti chiede proprio questo per prima cosa. Il lato a è sempre quello di fronte all'angolo A, e lo stesso vale per b con B e per c con C.

### Quale strada prendere

- **Tre lati:** si usa il teorema del coseno, girato in modo da ricavare gli angoli.
- **Due lati e l'angolo compreso:** il coseno dà il terzo lato, c² = a² + b² − 2ab·cos C.
- **Un lato e due angoli:** si trova il terzo angolo, poi si applica il teorema dei seni, a/sin A = b/sin B = c/sin C.
- **Due lati e un angolo non compreso:** ancora i seni, ma con attenzione.
- **Triangolo rettangolo:** bastano seno, coseno, tangente e, con i due cateti, il teorema di Pitagora.

L'area si ottiene in ogni caso con ½·a·b·sin C.

### Il caso ambiguo, con i numeri

Prendi a = 6, b = 8 e A = 30°. Dal teorema dei seni ricavi il seno di B, che però corrisponde a due angoli diversi, uno acuto e uno ottuso. Entrambi lasciano spazio al terzo angolo, quindi **le soluzioni sono due**.

Nella prima il lato c misura 11,40 e l'area è **22,80**. Nella seconda B vale 138,19°, c si riduce a 2,46 e l'area a 4,91. Se il testo dell'esercizio dice che B è ottuso, è questa la figura da tenere.

Cambia i dati in a = 10, b = 5 e lo stesso angolo A: ora il secondo candidato non sta in piedi, resta un solo triangolo, con B pari a 14,48°, c uguale a 14,01 e area 17,52.

### Come controllare il risultato

Al lato più lungo deve stare di fronte l'angolo più ampio. Se nel tuo foglio trovi il contrario, probabilmente hai associato un lato all'angolo sbagliato.

### Che cosa non fa

- Lavora nel piano: niente triangoli sferici.
- Gli angoli si inseriscono in **gradi**, non in radianti.
- Rifiuta tre lati in cui il maggiore raggiunge o supera la somma degli altri due, e le combinazioni di angoli che non lasciano posto al terzo.
- I decimali mostrati sono arrotondati: se li reinserisci per proseguire, piccole differenze sull'ultima cifra sono normali.
- Mostra il risultato, non la dimostrazione: nella verifica i passaggi vanno scritti da te.
