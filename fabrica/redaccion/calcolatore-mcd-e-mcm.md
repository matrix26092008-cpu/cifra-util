---
tema: calc-mcd-mcm-it
titulo: MCD e mcm di due numeri: come si calcolano
h1: MCD e mcm: calcola massimo comun divisore e minimo comune multiplo
titulo_seo: MCD e mcm: calcolatore con scomposizione in fattori primi
descripcion: Trova il massimo comun divisore e il minimo comune multiplo di due numeri interi con l'algoritmo di Euclide e guarda la scomposizione in fattori primi.
entradilla: Scrivi due numeri interi positivi e ottieni MCD, mcm e la scomposizione in fattori primi di ciascuno, con il procedimento di Euclide.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Ridurre una frazione, sommare frazioni con denominatori diversi, dividere oggetti in gruppi uguali: dietro a questi compiti ci sono sempre due numeri da cercare, il massimo comun divisore e il minimo comune multiplo. Lo strumento li calcola insieme e ti mostra anche i fattori primi dei due valori inseriti.

### Due definizioni da tenere a mente

Il **MCD** è il numero più grande che divide entrambi i valori senza resto. Il **mcm** è il numero più piccolo, maggiore di zero, che è multiplo di tutti e due. Se il MCD è 1 i numeri si dicono primi tra loro.

### Perché si usa l'algoritmo di Euclide

Elencare tutti i divisori diventa lungo quando i numeri crescono. Euclide propone un'altra strada: MCD(a, b) = MCD(b, a mod b). Dividi, prendi il resto, sostituisci la coppia e ripeti finché il resto è 0; l'ultimo divisore usato è il MCD. Il mcm si ricava poi con mcm(a, b) = a·b / MCD(a, b).

### Esempio svolto con 100 e 75

Dividi 100 per 75: quoziente 1 e resto 25. La coppia diventa 75 e 25. Dividendo 75 per 25 il resto è 0, quindi il **MCD è 25**. Per il mcm moltiplichi 100 per 75 e dividi per 25: ottieni **300**.

Il controllo con i fattori primi torna: 100 = 2²·5² e 75 = 3·5². Del 5 prendi la potenza più bassa per il MCD (5² = 25); per il mcm prendi ogni primo con l'esponente più alto, cioè 2²·3·5² = 300.

### Altre coppie per allenarti

- **8 e 12** hanno MCD 4 e mcm 24.
- **12 e 18** hanno MCD 6 e mcm 36.
- **48 e 180** hanno MCD 12 e mcm 720.
- **7 e 13** sono entrambi primi: MCD 1 e mcm 91.
- **15 e 15** restituiscono 15 sia come MCD sia come mcm.

### Che cosa non fa lo strumento

Accetta solo numeri interi da 1 a 1.000.000: zero, negativi e decimali sono esclusi. Con 1.000.000 e 999.999, che sono consecutivi, il MCD è 1 e il mcm vale 999.999.000.000, cioè il loro prodotto.

Se ti servono tre o più numeri, calcola il MCD dei primi due e poi quello tra il risultato e il terzo, e così via.

Tienilo come verifica dei tuoi passaggi: in classe conta soprattutto saper spiegare come ci sei arrivato.
