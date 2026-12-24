---
tema: calc-distribucion-normal-it
titulo: Dalla campana di Gauss alla probabilità che ti serve
h1: Calcolatore della distribuzione normale con punteggio z
titulo_seo: Calcolatore distribuzione normale: probabilità e valore z
descripcion: Calcolatore della distribuzione normale: inserisci media, scarto quadratico medio e soglie per ottenere P(X ≤ x), la probabilità di un intervallo e z.
entradilla: Indica la media, lo scarto quadratico medio e i valori che ti interessano. Vedi subito quanta probabilità sta sotto una soglia o fra due estremi.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-24
---

Altezze, errori di misura, punteggi di un test: molte grandezze si addensano attorno a un valore centrale e diventano rare man mano che te ne allontani. La distribuzione normale traduce questa forma a campana in numeri, a patto che tu conosca due parametri: la media μ e lo scarto quadratico medio σ.

### Il passaggio chiave: standardizzare

Di campane ne esistono infinite, una per ogni coppia di parametri. Per confrontarle si riporta tutto alla normale standard, con media 0 e scarto 1:

**z = (x − μ)/σ**

Il valore z dice di quanti scarti x si trova sopra la media (segno positivo) o sotto (segno negativo). A quel punto la probabilità cumulata è Φ(z), cioè l'area sotto la curva a sinistra di z. Per un intervallo basta una sottrazione: P(a ≤ X ≤ b) = Φ((b − μ)/σ) − Φ((a − μ)/σ).

### Esempio: stature in centimetri

Immagina stature con media 170 e scarto 10. Vuoi sapere quanto è probabile non superare 165, e quanto è probabile cadere fra 175 e 185.

- Per la soglia: z = (165 − 170)/10 = −0,50, e la probabilità vale 0,31.
- Gli estremi dell'intervallo diventano 0,50 e 1,50.
- L'area compresa fra i due è 0,24.

Il segno negativo del primo z non indica una probabilità negativa: segnala solo che 165 sta a sinistra del centro. Il risultato di una probabilità resta sempre fra 0 e 1.

### Controlli che puoi fare a occhio

Se x coincide con la media, ottieni 0,50, perché la curva è simmetrica. Un intervallo da uno scarto sotto a uno scarto sopra raccoglie 0,68; con estremi −1,96 e 1,96 sulla normale standard arrivi a 0,95. Se invece a e b sono uguali, l'area è 0,00: in un modello continuo il singolo punto non ha probabilità.

### Dove si ferma il calcolatore

Lo strumento non verifica che i tuoi dati siano davvero normali. Tempi di attesa, redditi o conteggi piccoli hanno spesso una coda lunga da un lato, e la campana li descrive male. Guarda prima un istogramma.

Ricorda poi che σ non è la varianza: se l'esercizio ti fornisce σ², estrai la radice prima di inserirlo. Infine, i risultati sono mostrati con due decimali, quindi nelle code estreme può comparire 0,00 oppure 1,00 anche quando il valore esatto è solo molto vicino. Il calcolo va in una sola direzione: dalla soglia alla probabilità, non dal percentile alla soglia.
