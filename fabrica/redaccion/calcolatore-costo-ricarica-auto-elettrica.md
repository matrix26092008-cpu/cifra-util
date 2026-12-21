---
tema: calc-coste-carga-coche-electrico-it
titulo: Quanto costa ricaricare un'auto elettrica per un dato percorso
h1: Costo ricarica auto elettrica: calcolatore per chilometri
titulo_seo: Costo ricarica auto elettrica: calcolatore per chilometri
descripcion: Calcola quanto spendi per ricaricare l'auto elettrica su un certo numero di chilometri, partendo dal consumo, dal prezzo del kWh e dalle perdite di ricarica.
entradilla: Indica i chilometri, il consumo ogni 100 km e il prezzo del kWh che paghi: lo strumento stima i kWh prelevati dalla rete e la spesa complessiva.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Il costo di un pieno di corrente dipende da tre cose: quanta strada fai, quanta energia consuma l'auto e quanto paghi ogni kWh. Questo calcolatore le mette insieme e aggiunge, se vuoi, le perdite che si verificano durante la ricarica.

### I dati richiesti

- **Chilometri** da percorrere.
- **Consumo** in kWh ogni 100 km, che trovi nella scheda tecnica o nel computer di bordo.
- **Prezzo del kWh**: lo scrivi tu, secondo il tuo contratto o la colonnina che usi. Lo strumento non ne suggerisce uno.
- **Perdite di ricarica** in percentuale, facoltative.

### Come si arriva al risultato

Prima si calcola l'energia dalla rete: km / 100 × consumo × (1 + perdite / 100). Poi la spesa: kWh dalla rete × prezzo del kWh. Accanto trovi il costo ogni 100 km, il costo al chilometro e i kWh che arrivano davvero in batteria.

### Esempio con 350 km

Con 350 km, consumo di 15,2 kWh ogni 100 km, prezzo di 0,25 € al kWh e nessuna perdita, servono **53,2 kWh**. La spesa è di **13,30 €**, pari a 3,80 € ogni 100 km, cioè circa 0,04 € al chilometro.

### Un anno di utilizzo, con perdite

Prova 12.000 km con lo stesso consumo, 0,22 € al kWh e il 10 % di perdite. L'energia prelevata sale a 2.006,4 kWh, di cui 1.824 finiscono in batteria. Il costo totale è **441,41 €**, ossia 3,68 € ogni 100 km.

### Altri confronti

- 100 km a 0,30 € al kWh costano 4,56 € (circa 0,05 € al km) con 15,2 kWh consumati.
- 500 km con consumo di 25 kWh ogni 100 km, 0,2 € al kWh e perdite del 100 %: servono 250 kWh dalla rete, 125 in batteria, per 50 € in tutto.
- Se il prezzo è 0, il costo è 0, ma i kWh restano: 250 km con 15,2 kWh ogni 100 km sono 38 kWh. Lo stesso vale con 0 km: costo e kWh sono nulli.

### Cosa non fa

Il risultato è una stima su un prezzo unico del kWh: se alterni casa e colonnine pubbliche con tariffe diverse, calcola ogni parte a parte. Non considera temperatura, velocità o tipo di percorso, che cambiano il consumo reale; per questo conviene inserire un valore medio misurato da te.
