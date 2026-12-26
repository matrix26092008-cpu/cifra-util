---
tema: calc-campo-magnetico-hilo-solenoide-it
titulo: Tre geometrie, tre formule per il campo B
h1: Campo magnetico di filo, spira e solenoide: il calcolatore
titulo_seo: Campo magnetico di filo, spira e solenoide: calcolo B
descripcion: Calcola il campo magnetico di un filo rettilineo, al centro di una spira o dentro un solenoide: formule, unità da inserire, esempio svolto e limiti del modello.
entradilla: Scegli la forma del conduttore, inserisci la corrente e le misure in centimetri e leggi l'intensità del campo in microtesla.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Lo stesso filo percorso dalla stessa corrente produce campi molto diversi a seconda di come lo pieghi. Disteso, il campo si diluisce allontanandosi; chiuso ad anello, si concentra nel centro; avvolto in tante spire ravvicinate, diventa quasi uniforme all'interno.

### Quale formula usare

| Situazione | Formula | Cosa inserisci |
|---|---|---|
| Filo rettilineo | B = μ0·I / (2π·d) | corrente e distanza dal filo |
| Centro di una spira | B = μ0·N·I / (2R) | corrente, raggio, numero di giri |
| Interno di un solenoide | B = μ0·μr·N·I / L | corrente, spire, lunghezza, permeabilità |

La corrente va in ampere, le lunghezze in centimetri: la conversione in metri è automatica. La grandezza μr è adimensionale e vale 1 se nel solenoide non c'è un nucleo.

### Esempio: un solenoide in aria

Prendi 500 spire distribuite su 25 cm, con una corrente di 2 A e μr pari a 1.

1. La densità di avvolgimento è di 2.000 spire al metro.
2. Moltiplicando per la corrente e per μ0 si ottiene un campo di **5.026,55 µT**.
3. In altra unità sono 5,03 mT.

Nota che contano le spire per unità di lunghezza, non il totale: infatti 1000 spire su 50 cm, con 1 A, hanno la stessa densità ma metà corrente, e danno 2.513,27 µT.

### L'effetto del nucleo

Con 100 spire su 20 cm, 0,5 A e un nucleo con μr uguale a 200 si arriva a 62.831,85 µT, cioè 62,83 mT. Il fattore μr entra nella formula come semplice moltiplicatore, quindi il calcolatore lo tratta come costante.

### Fin dove arriva il modello

- Il filo è considerato rettilineo e molto lungo rispetto alla distanza d; vicino alle estremità di un tratto corto il risultato non vale.
- Per la spira il valore si riferisce solo al centro. Fuori dall'asse servono altri strumenti.
- Il solenoide è quello ideale: lungo, con spire fitte. Ai bordi il campo reale è più debole di quello interno.
- Nei materiali ferromagnetici la permeabilità cambia con il campo applicato e il ferro può saturare: un unico numero è solo un'approssimazione.
- Il risultato è il modulo di B. Il verso lo ricavi con la regola della mano destra.

Per un controllo rapido sul filo: 5 A a 10 cm danno 10,00 µT, mentre 20 A a 2 cm portano a 200,00 µT.
