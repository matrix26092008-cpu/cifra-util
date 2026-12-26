---
tema: calc-configuracion-electronica-it
titulo: Dal numero atomico agli orbitali occupati
h1: Calcolatore della configurazione elettronica di un elemento
titulo_seo: Configurazione elettronica: calcolatore da numero atomico
descripcion: Inserisci il numero atomico da 1 a 108 e ottieni la configurazione elettronica dello stato fondamentale, gli elettroni per livello e le eccezioni.
entradilla: Scrivi Z e leggi la configurazione abbreviata, la distribuzione nei livelli e se l’elemento si discosta dalla regola di riempimento.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

In un atomo neutro gli elettroni sono tanti quanti i protoni, cioè Z. La configurazione elettronica dice in quali orbitali si trovano quando l’atomo è nello stato di minima energia.

### Come leggere la notazione

Ogni gruppo ha tre informazioni: il livello, il tipo di sottolivello e il numero di elettroni. In 2p6 ci sono 6 elettroni nel sottolivello p del secondo livello.

Per accorciare la scrittura, il gas nobile che precede l’elemento viene indicato tra parentesi quadre. Il neon, con Z = 10, è 1s2 2s2 2p6, ossia [He] 2s2 2p6: 2 elettroni nel primo livello e 8 nel secondo.

### Le regole che conosci, e i loro limiti

Il principio di Pauli ammette al massimo due elettroni per orbitale, con spin opposti. La regola di Hund li distribuisce prima singolarmente negli orbitali della stessa energia. L’ordine di riempimento dà una previsione, che però in alcuni casi non coincide con lo stato fondamentale tabulato.

### Il caso del cromo

Con Z = 24 la regola suggerirebbe [Ar] 3d4 4s2. La configurazione effettiva è invece **[Ar] 3d5 4s1**, con livelli occupati da 2, 8, 13 e 1 elettroni. Il calcolatore segnala questa differenza come eccezione.

Altre eccezioni istruttive:

- Z = 46: [Kr] 4d10, senza elettroni nel quinto livello;
- Z = 57: [Xe] 5d1 6s2 al posto di [Xe] 4f1 6s2;
- Z = 103: [Rn] 5f14 7s2 7p1.

Il ferro, Z = 26, segue invece la regola: [Ar] 3d6 4s2.

### Che cosa resta fuori

L’intervallo disponibile va da 1 a 108, secondo la tabulazione del NIST. Il risultato riguarda l’atomo neutro isolato nello stato fondamentale: non descrive ioni, stati eccitati né il comportamento dell’elemento dentro un composto. Se devi scrivere la configurazione di uno ione, parti da quella dell’atomo e togli o aggiungi elettroni, ricordando che nei metalli di transizione escono per primi quelli del sottolivello s più esterno.

Per lo studio, prova prima a riempire gli orbitali da solo e usa il risultato come verifica.
