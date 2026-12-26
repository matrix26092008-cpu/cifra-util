---
tema: calc-legge-faraday-it
titulo: Forza elettromotrice indotta: quando il flusso cambia
h1: Legge di Faraday: calcolatore della fem indotta
titulo_seo: Legge di Faraday: calcolo della fem indotta e del flusso
descripcion: Calcolate il flusso magnetico e la forza elettromotrice media indotta in una bobina, variando il campo, l'area o direttamente il flusso nell'intervallo dato.
entradilla: Scegliete che cosa varia, inserite spire e tempo: il segno e il modulo della fem arrivano subito.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---
In una bobina compare una tensione indotta soltanto se il flusso magnetico che la attraversa cambia. Il calcolatore quantifica questo effetto come media su un intervallo di tempo.

### Le due relazioni

Il flusso attraverso una spira è Φ = B·A·cos θ, dove θ è l'angolo tra il campo e la normale alla superficie. La legge di Faraday dice che ε = −N·(Φ2 − Φ1)/Δt, con N numero di spire.

### Variazione del campo

Cento spire di area 100 cm², perpendicolari al campo (θ = 0), vedono B salire da 0 a 0,5 T in 0,1 s. Il prodotto N·ΔΦ vale 0,50 Wb e la fem media è −5 V. Il segno meno riflette il verso previsto dalla formula rispetto all'aumento del flusso.

Se il campo diminuisce, il segno si ribalta: con 200 spire, 0,05 m², un angolo di 60 gradi e B che scende da 0,8 a 0,2 T in 20 ms si ottengono 150 V. Il breve intervallo spiega il valore elevato.

### Variazione dell'area o del flusso

Con 50 spire in un campo di 400 mT, riducendo l'area da 200 a 50 cm² in mezzo secondo, risultano 0,60 V.

Se i flussi sono già noti, basta inserirli: una sola spira che passa da 3 a 7 mWb in 2 ms ha una fem di −2 V, in modulo 2 V.

### Risultati nulli

Un valore zero non indica un guasto. Se il piano della spira è parallelo al campo, cioè θ = 90 gradi, il flusso resta nullo anche mentre B cresce. Allo stesso modo, un flusso costante di 0,02 Wb non induce nulla, per quante siano le spire: nel caso provato erano 500.

### Cosa non calcola

- Non fornisce il valore istantaneo: se il flusso varia in modo irregolare, la media può nascondere picchi.
- Non determina la corrente, per la quale occorre conoscere la resistenza del circuito.
- Presuppone un campo uniforme sulla superficie e un angolo che non cambia durante l'intervallo.

Prima di leggere il risultato verificate le unità scelte per area, campo e tempo, perché millisecondi e secondi differiscono di un fattore mille.
