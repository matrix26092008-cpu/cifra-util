---
tema: calc-bayes-it
titulo: Aggiornare una probabilità dopo aver visto un indizio
h1: Teorema di Bayes: calcolatore della probabilità condizionata
titulo_seo: Teorema di Bayes: calcolatore di probabilità a priori
descripcion: Calcola P(A|B) con il teorema di Bayes partendo dalla probabilità a priori e dalle due verosimiglianze, con probabilità totale di B ed esempio del test raro.
entradilla: Servono tre numeri tra 0 e 1: quanto è probabile A in partenza e quanto è probabile B quando A è vero oppure falso.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### Due passaggi

Prima si ricava la probabilità complessiva dell'indizio B, sommando i due modi in cui può presentarsi: P(B) = P(B|A)·P(A) + P(B|no A)·(1 − P(A)). Poi si guarda quale parte di quel totale proviene da A: P(A|B) = P(B|A)·P(A) / P(B).

### L'esempio che sorprende

Immagina una condizione con probabilità a priori 0,01. Un esame risulta positivo con probabilità 0,99 quando la condizione c'è e con probabilità 0,05 quando non c'è. La probabilità totale di un esito positivo è 0,06. Quella di avere davvero la condizione dopo il positivo è però solo 0,17.

Il motivo è che i soggetti sani sono talmente più numerosi che anche una piccola quota di falsi allarmi supera i veri positivi. Scambiare P(B|A) con P(A|B) è il classico errore di ragionamento.

### Quando l'indizio conta e quando no

- Con probabilità a priori 0,5 e verosimiglianze 0,8 e 0,2, il risultato è 0,80.
- Se B ha la stessa probabilità nei due casi, per esempio 0,5 e 0,5 con A a 0,3, l'osservazione non insegna nulla: resta 0,30.
- Un'ipotesi con probabilità iniziale 0 rimane a 0, e una data per certa rimane a 1, qualunque cosa si osservi.

### Un controllo con le frequenze

Per capire un risultato, immagina molti casi concreti invece delle probabilità: dividili in chi ha A e chi no, poi conta in ciascun gruppo quante volte compare B. La quota di A tra tutti i casi con B è il numero che cerchi. Se il conto a mano si discosta molto, probabilmente hai scambiato le due verosimiglianze.

### Indicazioni per l'uso

Scrivi le probabilità come numeri decimali, non come percentuali. Verifica che le due verosimiglianze si riferiscano allo stesso indizio; non devono sommare a 1, perché riguardano ipotesi diverse.

Lo strumento considera soltanto due alternative, A e non A. Con tre o più ipotesi serve la forma generale della formula. Il risultato vale quanto i dati inseriti: se la probabilità a priori è una congettura, anche quella a posteriori lo sarà. Non sostituisce la lettura di un referto, che va discusso con un medico che conosce il caso concreto.
