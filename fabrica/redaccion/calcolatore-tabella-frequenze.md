---
tema: calc-tabla-frecuencias-it
titulo: Organizzare un elenco di dati in una tabella di frequenze
h1: Calcolatore di tabella delle frequenze con grafico a barre
titulo_seo: Tabella delle frequenze online: assolute e relative
descripcion: Incolla un elenco di numeri o parole e ottieni frequenze assolute, relative e cumulate con il grafico a barre. Con un esempio svolto passo dopo passo.
entradilla: Scrivi i tuoi dati, numerici o testuali: ogni valore distinto viene contato, rapportato al totale e disegnato come barra.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Un elenco disordinato dice poco. Raggruppando i valori uguali si vede subito quale compare più spesso e come si distribuisce il resto.

### Le tre colonne

- **Frequenza assoluta**: quante volte compare un valore.
- **Frequenza relativa**: la frequenza assoluta divisa per il numero di dati.
- **Frequenza cumulata**: la somma delle frequenze fino a quel valore compreso.

Moltiplicando per 100 la frequenza relativa hai la percentuale.

### Esempio con dieci numeri

Dati: 2, 3, 1, 2, 4, 2, 3, 2, 1, 3.

| Valore | Assoluta | Relativa | Cumulata |
|---|---|---|---|
| 1 | 2 | 0,20 | 2 |
| 2 | 4 | 0,40 | 6 |
| 3 | 3 | 0,30 | 9 |
| 4 | 1 | 0,10 | 10 |

Il valore 2 è il più frequente: rappresenta il 40% delle osservazioni. L’ultima cumulata coincide con il totale, un controllo rapido da fare sempre.

### Anche con le parole

Per l’elenco rosso, blu, rosso, verde, rosso i valori distinti sono 3. Rosso ha frequenza assoluta 3 e relativa 0,60. Con categorie prive di un ordine naturale, come i colori, la cumulata ha però poco significato: leggila solo quando i valori si possono mettere in fila.

### Arrotondamenti

Con 8 dati tutti diversi ciascun valore pesa per il 12,50% del totale. Scrivendo le frequenze relative con due soli decimali, l’arrotondamento può far sì che la somma delle relative non dia esattamente 1. Non è un errore di conteggio.

### Limiti

La tabella considera ogni valore separatamente e non forma classi. Con misure continue, per esempio altezze tutte differenti, otterresti tante righe quanti sono i dati: in quel caso conviene definire prima gli intervalli a mano. Controlla anche come scrivi le parole, perché grafie diverse possono finire in righe diverse. Infine, la tabella descrive il campione che hai inserito: da sola non permette di trarre conclusioni su una popolazione più ampia.
