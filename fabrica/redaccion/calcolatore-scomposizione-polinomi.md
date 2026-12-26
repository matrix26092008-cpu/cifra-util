---
tema: calc-raices-polinomio-it
titulo: Dalle radici razionali ai fattori, un passo alla volta
h1: Scomposizione di polinomi di terzo e quarto grado online
titulo_seo: Scomporre un polinomio online: radici razionali e fattori
descripcion: Scrivi i coefficienti di un polinomio di terzo o quarto grado e ottieni radici razionali, fattore comune e scomposizione, con il metodo spiegato passo passo.
entradilla: Bastano i coefficienti interi, dal grado più alto al termine noto, per trovare le radici razionali e scrivere il polinomio come prodotto.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Scomporre un polinomio significa riscriverlo come prodotto di pezzi più semplici. Per i gradi 3 e 4 il punto di partenza è cercare i numeri razionali che lo annullano: ognuno corrisponde a un fattore di primo grado.

### Come si inseriscono i dati

Scrivi i coefficienti separati da spazi, partendo dalla potenza più alta. Le potenze mancanti vanno segnate con 0: per x³ − 3x² + 4 la sequenza è «1 −3 0 4». Sono ammessi solo interi, e il primo non può essere nullo.

### Il criterio delle candidate

Se la frazione irriducibile r/q è radice, allora r divide il termine noto e q divide il coefficiente del grado massimo. L'elenco delle possibilità è quindi finito. Ogni candidata che funziona viene tolta dividendo per (q·x − r), poi si ripete sul quoziente: in questo modo anche le radici doppie vengono contate quante volte compaiono.

### Esempio con una radice frazionaria

Consideriamo 2x³ − 3x² − 11x + 6.

- Le radici razionali sono tre: −2, 0,5 e 3.
- La radice 0,5 corrisponde al fattore (2x − 1).
- La scomposizione è **(x + 2)(2x − 1)(x − 3)**.

Sviluppando il prodotto si ritrova il polinomio di partenza, ed è il modo più sicuro per controllare il risultato a mano.

### Quando le radici razionali non bastano

Con x⁴ + 4 non esiste alcun numero razionale che lo annulli, eppure si scompone in due trinomi di secondo grado: (x² − 2x + 2)(x² + 2x + 2). Il calcolatore, davanti a un quarto grado rimasto intero, prova proprio questa strada con coefficienti interi.

Diverso è il caso di x³ − 2: non ha radici razionali e resta un unico fattore.

### Fattore comune e radici nulle

Se tutti i coefficienti hanno un divisore in comune, viene raccolto subito: in 3x³ − 24 si estrae 3 e rimane x³ − 8, che ha la sola radice razionale 2, accompagnata da un fattore di secondo grado. Quando il termine noto è zero, si raccoglie prima la x.

### Limiti

Sono accettati soltanto i gradi 3 e 4. Le radici irrazionali o complesse non compaiono tra quelle razionali: restano racchiuse nei fattori di secondo grado o superiore. Un polinomio con coefficienti decimali va prima moltiplicato per una potenza di 10 che li renda interi, ricordando che il fattore introdotto non cambia le radici.
