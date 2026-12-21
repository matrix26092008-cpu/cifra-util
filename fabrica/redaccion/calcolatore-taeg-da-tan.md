---
tema: calc-tae-desde-tin-it
titulo: Dal TAN al TAEG: quanto pesano le spese iniziali
h1: Calcolatore TAEG da TAN: costo reale di un prestito
titulo_seo: Calcolatore TAEG da TAN: il costo reale del prestito
descripcion: Parti da importo, durata, TAN, frequenza delle rate e spese iniziali per ottenere il TAEG: il tasso che confronta davvero due offerte di prestito diverse.
entradilla: Il TAN da solo non basta a confrontare due prestiti. Con questo strumento ricavi il TAEG tenendo conto di quante rate paghi in un anno e delle spese iniziali.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Due banche possono proporti lo stesso TAN e farti pagare cifre molto diverse. Il motivo sta in ciò che il TAN non guarda: le spese una tantum e il ritmo con cui paghi le rate. Il TAEG li mette insieme in un unico tasso annuo, ed è quello che ti serve per mettere a confronto le offerte.

### Dati da inserire

- L'**importo** del prestito.
- La **durata in anni**.
- Il **TAN**, in percentuale.
- Le **spese iniziali**, se ci sono.
- Il **numero di rate all'anno**: una, due, quattro o dodici.

### Il ragionamento dietro il numero

Il calcolatore parte dalla rata costante, ottenuta con la formula **C·i/(1 − (1+i)^−n)**, in cui il tasso periodico i è il TAN diviso per il numero di rate annue. Poi cerca il tasso annuo X che rende uguali due cose: la somma ricevuta e il valore attuale di tutte le rate più le spese. È la stessa idea dell'equazione di base prevista dalla normativa di Banca d'Italia per il credito ai consumatori.

Senza spese la soluzione è diretta: X = (1+i)^p − 1, dove p è il numero di rate annue. Con le spese non esiste una formula chiusa, e il calcolatore la risolve per approssimazioni successive, con 200 passi di bisezione.

### Esempi risolti

**Nessuna spesa, rate mensili.** Su 1.000 € in 1 anno con TAN al 12% la rata è di 88,85 € e il TAEG sale al **12,68%**. Qui la differenza viene solo dalla capitalizzazione mensile.

**Rate annuali.** Su 5.000 € in 10 anni con TAN al 5% e una sola rata all'anno, rata di 647,52 € e TAEG di **5,00%**: tasso nominale e tasso effettivo coincidono.

**Con spese iniziali.** Su 10.000 € in 5 anni, TAN al 6% e 300 € di spese, la rata resta 193,33 € ma il TAEG diventa **7,52%**. Le spese aggiungono più di un punto e mezzo.

**Spese senza interessi.** Anche con TAN a zero, 1.000 € in 1 anno con 50 € di spese danno un TAEG di **10,01%**.

### Limiti

- Si assumono rate tutte uguali e pagate a intervalli regolari.
- Non rientrano assicurazioni o altre voci che il contratto potrebbe richiedere, a meno che tu non le inserisca tra le spese iniziali.
- Il risultato è una stima: il TAEG ufficiale è quello scritto nel documento informativo della tua banca.
