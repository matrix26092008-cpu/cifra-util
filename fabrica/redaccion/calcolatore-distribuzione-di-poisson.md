---
tema: calc-distribucion-poisson-it
titulo: Contare eventi rari: come si legge la legge di Poisson
h1: Calcolatore distribuzione di Poisson: P(X = k) e cumulate
titulo_seo: Distribuzione di Poisson: calcolatore di P(X = k) online
descripcion: Calcola P(X = k), le probabilità cumulate, media, varianza e deviazione standard della distribuzione di Poisson, con esempi svolti e limiti del modello.
entradilla: Scegli il numero medio di eventi λ e il conteggio k che ti interessa: ottieni la probabilità puntuale, quelle cumulate e gli indici della variabile.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Quante chiamate arrivano a un centralino in un intervallo fissato? Quanti refusi compaiono in una pagina? Quando conti eventi che capitano in modo indipendente, con un ritmo medio stabile, la variabile di Poisson è il primo modello da provare.

### Un solo parametro

La formula è P(X = k) = e^(−λ)·λ^k/k!, dove k è un intero che parte da 0 e λ è il numero medio di eventi nell'intervallo considerato. Non serve altro: media e varianza coincidono entrambe con λ, quindi la deviazione standard è la sua radice quadrata.

Il calcolatore mostra quattro letture che conviene non confondere:

- **esattamente k**: la probabilità puntuale;
- **al massimo k**: la somma da 0 fino a k;
- **almeno k**: da k in poi, k compreso;
- **più di k**: da k in poi, k escluso.

### Un esempio passo per passo

Supponi λ = 2 e chiediti quanto è probabile osservare 3 eventi. Il risultato è **0,18**. La probabilità di fermarsi a 3 o meno vale 0,86, mentre quella di arrivare almeno a 3 è 0,32. La somma delle ultime due supera 1 perché il valore 3 è contato in entrambe: è l'errore più frequente negli esercizi. La deviazione standard è 1,41.

Con lo stesso λ, la probabilità che non accada nulla (k = 0) è 0,14.

### Che cosa cambia quando λ cresce

Con λ = 1, avere un solo evento ha probabilità 0,37 e averne più di uno 0,26. Con λ = 100, il conteggio esattamente uguale alla media ha probabilità di appena 0,04: non è un paradosso. I valori possibili sono tanti e la probabilità si distribuisce su di essi, con una deviazione standard di 10,00.

All'estremo opposto, con λ = 0,5 ottenere 2 eventi vale 0,08 e ottenerne almeno 2 vale 0,09.

### Quando il modello non regge

La formula calcola sempre un numero, anche se le ipotesi sono sbagliate. Controlla tu che gli eventi non si attirino né si escludano a vicenda: gli arrivi a gruppi, per esempio una comitiva allo sportello, violano l'indipendenza. Anche il ritmo medio deve restare costante; se nelle ore di punta cambia, separa i periodi e usa un λ diverso per ciascuno.

Ricorda inoltre di riferire λ allo stesso intervallo della domanda: se raddoppi la durata osservata, raddoppia anche il parametro. Se i tuoi dati mostrano una varianza molto diversa dalla media, è un segnale che serve un'altra distribuzione. I risultati sono arrotondati a due decimali, quindi probabilità molto piccole possono apparire come zero.
