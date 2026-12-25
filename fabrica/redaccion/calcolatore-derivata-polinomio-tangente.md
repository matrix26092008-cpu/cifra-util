---
tema: calc-derivada-polinomio-it
titulo: Dalla derivata alla retta che sfiora la curva
h1: Derivata di un polinomio e retta tangente in un punto
titulo_seo: Derivata di un polinomio e tangente: calcolatore online
descripcion: Inserisci i coefficienti del polinomio e l'ascissa: ottieni la derivata, il coefficiente angolare, l'equazione della retta tangente e il grafico.
entradilla: Un aiuto per controllare gli esercizi di analisi del quinto anno: scrivi i coefficienti, scegli il punto e confronta il risultato con il tuo.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Il coefficiente angolare della tangente in un punto è il valore che la derivata assume proprio lì. Da questa idea discende tutto il procedimento, che per i polinomi richiede pochi passaggi meccanici.

### La regola usata

Ogni termine c·xᵏ diventa k·c·xᵏ⁻¹: l'esponente scende davanti come fattore e poi diminuisce di uno. Il termine noto ha derivata nulla. Trovata P′(x), la retta tangente nel punto di ascissa a si scrive y = m·x + n, dove m = P′(a) e n = P(a) − m·a.

### Un esercizio svolto: P(x) = x² − 4x + 3 in x = 5

Nel campo dei coefficienti scrivi «1 -4 3», partendo dal grado più alto. Poi:

1. derivi e ottieni P′(x) = 2x − 4;
2. calcoli il valore del polinomio, P(5) = 8;
3. calcoli la pendenza, P′(5) = 6;
4. ricavi l'intercetta, 8 − 6·5 = −22.

La tangente è quindi **y = 6x − 22**. Un controllo rapido: per x = 5 la retta restituisce 8, lo stesso valore della parabola.

### Casi che conviene provare

- Con «7» il polinomio è costante: derivata zero e tangente orizzontale y = 7.
- Con «0.5 0 1» e x = 4 hai P(4) = 9, pendenza 4 e retta y = 4x − 7.
- Con «3 -2 0 5» nell'origine la pendenza è nulla: la tangente è y = 5, anche se la funzione non è costante.

Quest'ultimo caso ricorda che una derivata uguale a zero non basta per parlare di massimo o minimo: bisogna studiare il segno di P′ a sinistra e a destra del punto.

### Che cosa non fa

Accetta al massimo 7 coefficienti, quindi arriva al grado 6. Non tratta quozienti, radici, logaritmi o funzioni goniometriche, e non applica la regola della catena a espressioni tra parentesi: sviluppa prima i prodotti e riordina i termini per potenze decrescenti. Se manca una potenza, lascia al suo posto uno zero, altrimenti tutti i gradi successivi scalano e il risultato riguarda un altro polinomio. I valori molto grandi vengono mostrati arrotondati. In verifica scrivi sempre i passaggi: il numero finale da solo non dimostra che hai applicato la regola nel modo giusto.
