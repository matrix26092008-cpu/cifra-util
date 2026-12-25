---
tema: calc-crecimiento-exponencial-it
titulo: Crescere o calare di una percentuale fissa a ogni passo
h1: Crescita esponenziale: calcolatore con raddoppio e dimezzamento
titulo_seo: Crescita esponenziale: calcolo, raddoppio e semivita
descripcion: Calcola il valore finale di una crescita o decrescita esponenziale a tasso costante, con tempo di raddoppio o di dimezzamento ed esempi facili da verificare.
entradilla: Indica il valore iniziale, il tasso per periodo, il numero di periodi e la direzione. Il risultato mostra dove arrivi e in quanto tempo raddoppi o dimezzi.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### La regola di fondo

In un processo esponenziale la variazione di ogni periodo è proporzionale a quanto c'è già. La formula è N = N0·(1 + r)^t se la quantità aumenta, con il segno meno se diminuisce. Il tasso r va inteso per periodo: se i periodi sono mesi, anche la percentuale deve essere mensile.

### Tre periodi al 10%

Parti da 1.000 e applica un aumento del 10% per tre volte. Ottieni 1.331, con un incremento di 331. Sommare tre volte 100 sarebbe sbagliato, perché dal secondo passaggio la percentuale agisce anche su quanto si era già aggiunto. Il fattore moltiplicativo di un singolo periodo è 1,10.

Il tempo di raddoppio è ln 2 / ln(1 + r): a questo tasso servono 7,27 periodi.

### Quando si scende

Nel decadimento la base è minore di 1. Con 800 iniziali e un calo del 50%, dopo tre periodi restano 100, e la semivita è esattamente un periodo. Con 200 e un calo del 20%, dopo due periodi restano 128; per arrivare alla metà ne occorrono 3,11.

Un calo del 20% seguito da un aumento del 20% non riporta al punto di partenza, perché le due percentuali si applicano a basi diverse.

### Casi limite utili come controllo

- Con tasso zero nulla si muove: 50 resta 50 anche dopo dieci periodi.
- Con zero periodi il risultato coincide con il valore iniziale.
- Un aumento del 100% significa raddoppiare a ogni passo: 500 diventa 8.000 dopo quattro periodi.
- Il tempo può essere frazionario: 100 al 21% per mezzo periodo dà 110.

### Fin dove fidarsi

Il modello presume che il tasso resti identico per tutta la durata. Popolazioni, contagi o investimenti reali raramente si comportano così a lungo: intervengono risorse limitate, imposte, costi, fluttuazioni. Allungando molto il numero di periodi, le cifre diventano enormi e perdono significato pratico. Considera quindi la proiezione come la risposta alla domanda «che cosa succederebbe se il ritmo non cambiasse», non come una previsione.
