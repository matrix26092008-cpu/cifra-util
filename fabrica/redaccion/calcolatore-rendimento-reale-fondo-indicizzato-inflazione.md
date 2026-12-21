---
tema: calc-fondo-indexado-rentabilidad-real-it
titulo: Quanto vale davvero domani il capitale del tuo fondo
h1: Calcolatore rendimento reale fondo indicizzato e inflazione
titulo_seo: Calcolatore rendimento reale fondo indicizzato e inflazione
descripcion: Scopri quanto varrà in euro di oggi il capitale del tuo fondo indicizzato, con versamenti mensili, rendimento annuo e inflazione, e il tasso reale esatto.
entradilla: Inserisci capitale iniziale, versamento mensile, rendimento annuo, inflazione e anni: il calcolatore ti mostra il capitale finale e il suo valore in euro di oggi.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Un fondo che cresce non rende per forza di più: se i prezzi salgono, ogni euro futuro compra meno. Questo strumento mette di fianco due cifre, il capitale che il fondo raggiunge e quanto vale quel capitale misurato con il potere d'acquisto di oggi.

### Cosa devi inserire

- il **capitale iniziale** in euro, anche zero;
- il **versamento mensile**, anche zero;
- il **rendimento annuo** che ipotizzi per il fondo;
- l'**inflazione annua** che ipotizzi;
- gli **anni** di durata.

Rendimento e inflazione li scegli tu: il calcolatore non li stima e non ne suggerisce di "giusti".

### Come si calcola

Il rendimento annuo r viene trasformato in un tasso mensile equivalente, i = (1+r)^(1/12) − 1. Con N = 12 · anni mesi, il capitale finale è C0·(1+i)^N + V·((1+i)^N − 1)/i, dove V è il versamento mensile; se i vale 0 la formula si riduce a C0 + V·N. Poi si divide per (1+inflazione) elevato agli anni, e il risultato è il valore in euro di oggi.

Accanto compaiono due tassi reali. Il **tasso reale approssimato** è la regola pratica r − inflazione. Il **tasso reale esatto** è (1+r)/(1+inflazione) − 1, la stessa relazione che la Banca d'Italia presenta nel suo quaderno didattico, dove ricorda anche la scorciatoia della sottrazione.

### Un esempio risolto

Versi 200 € al mese per 30 anni, partendo da zero, con rendimento del 6 % e inflazione del 3 %. In totale metti da parte 72.000,00 €. Il capitale finale è 194.902,59 €, ma in euro di oggi vale 80.297,29 €. Il tasso reale approssimato è 3,00 %, quello esatto 2,91 %.

Un secondo caso, in direzione opposta: 5.000 € iniziali più 50 € al mese per 15 anni, rendimento del 2 % e inflazione del 4 %. Hai versato 14.000,00 €, il fondo arriva a 17.200,17 €, ma in euro di oggi sono solo 9.550,64 €. Qui il tasso reale è negativo: −2,00 % approssimato, −1,92 % esatto.

### Perché i due tassi differiscono

Più rendimento e inflazione sono vicini a zero, più la sottrazione e la formula esatta si avvicinano. Con numeri alti si allontanano: con rendimento 100 % e inflazione 50 %, la sottrazione dà 50,00 % e il valore esatto 33,33 %.

### Limiti da tenere presenti

- Il rendimento è costante ogni anno: un fondo vero oscilla, e l'ordine dei buoni e dei cattivi anni conta.
- L'inflazione è costante e unica per tutto il periodo.
- I versamenti avvengono ogni mese, con lo stesso importo.
- Non sono considerati costi di gestione, commissioni né imposte.

Usa i risultati come scenario di confronto tra ipotesi diverse, non come previsione.
