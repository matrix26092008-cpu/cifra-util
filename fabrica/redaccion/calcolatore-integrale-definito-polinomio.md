---
tema: calc-integral-definida-polinomio-it
titulo: Quando l'integrale è zero ma l'area non lo è
h1: Integrale definito di un polinomio e calcolo dell'area
titulo_seo: Integrale definito di un polinomio: calcolatore con area
descripcion: Calcola l'integrale definito tra a e b di un polinomio e l'area compresa tra curva e asse x, con i punti in cui cambia segno e il grafico colorato.
entradilla: Valore dell'integrale e misura dell'area sono due risposte diverse: qui le vedi una accanto all'altra, con il disegno della regione.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

### Un caso istruttivo

Prendi P(x) = x³ − 6x² + 11x − 6 tra 0 e 4, cioè la stringa «1 -6 11 -6». La curva attraversa l'asse in 1, 2 e 3, quindi nell'intervallo si alternano quattro zone, sotto e sopra. Sommando con il segno, i contributi si annullano e l'integrale vale **0,00**. L'area, invece, è **5,00**.

Chi scrive che la regione ha area nulla confonde le due grandezze: nessuna superficie disegnata sul foglio è sparita, sono soltanto i segni ad averla compensata.

### Come si calcola

La primitiva di un polinomio si ottiene termine per termine, aumentando l'esponente di uno e dividendo per il nuovo esponente. Il teorema fondamentale del calcolo dà poi l'integrale come F(b) − F(a).

Per l'area serve un passo in più:

- individua gli zeri interni all'intervallo nei quali il segno cambia davvero;
- integra separatamente ogni tratto;
- somma i valori assoluti.

Uno zero in cui la curva tocca l'asse senza attraversarlo non obbliga a spezzare il calcolo. Succede con (x − 1)² tra 0 e 2, dove integrale e area coincidono a 0,67.

### L'ordine degli estremi

Con x² da 0 a 3 il risultato è 9. Se parti da 3 e arrivi a 0 ottieni −9, perché invertire gli estremi cambia il segno; l'area rimane 9. Con estremi uguali l'intervallo ha ampiezza nulla e anche il risultato è zero.

### Limiti dello strumento

Puoi inserire fino a 6 coefficienti, dunque polinomi di grado non superiore a 5, scritti dal più alto al termine noto con gli zeri al posto delle potenze assenti. Non calcola l'area racchiusa fra due curve in modo diretto: sottrai prima le due espressioni e inserisci la differenza. Restano fuori gli integrali impropri e le funzioni che non sono polinomi. Volumi di rotazione, anch'essi nel programma, vanno impostati a mano. Gli zeri sono cercati per via numerica, perciò nei tuoi appunti conviene riportare la forma esatta, con frazioni o radicali, quando l'esercizio la richiede.
