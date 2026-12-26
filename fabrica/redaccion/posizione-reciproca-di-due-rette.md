---
tema: calc-posicion-relativa-rectas-it
titulo: Come capire se due rette si incontrano nel piano
h1: Posizione reciproca di due rette: incidenti, parallele, coincidenti
titulo_seo: Posizione reciproca di due rette: calcolo e angolo
descripcion: Scopri se due rette sono incidenti, parallele o coincidenti partendo dalle equazioni in forma implicita, con punto di intersezione, angolo ed esempio svolto.
entradilla: Inserisci i coefficienti a, b e c delle due rette. Ottieni il tipo di posizione e, se c’è un solo punto comune, le sue coordinate e l’angolo.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Il punto di partenza sono due equazioni in forma implicita, ax + by + c = 0. Risolverle insieme significa cercare i punti che appartengono a entrambe le rette, e il risultato può essere un punto, nessuno oppure tutta una retta.

### Un solo numero per decidere

Calcola **det = a₁b₂ − a₂b₁**. È il determinante del sistema.

Quando è diverso da zero le rette sono incidenti. Le coordinate dell’intersezione sono:

- x = (b₁c₂ − b₂c₁)/det
- y = (a₂c₁ − a₁c₂)/det

Quando invece è zero le rette hanno la stessa direzione. Per distinguere i due casi guarda il termine noto: se un’intera equazione è un multiplo dell’altra, le rette coincidono; se la proporzione vale per a e b ma non per c, sono parallele e distinte.

### Esempio svolto

Studiamo x − y = 0, cioè la bisettrice del primo e terzo quadrante, e x + 3y − 8 = 0.

Il determinante vale 4, dunque c’è un’intersezione. Applicando le formule trovi x = 2 e y = 2, un punto che sta sulla bisettrice, come doveva essere.

Per l’angolo si usa tan θ = |det|/|a₁a₂ + b₁b₂|. In questo caso il risultato è di circa 63,43°. La formula restituisce l’angolo acuto, oppure retto, tra le due rette.

### Perpendicolari e rette verticali

Se a₁a₂ + b₁b₂ = 0, le rette sono perpendicolari: il denominatore si annulla e l’angolo è di 90°. Succede per esempio con 3x − 4y + 5 = 0 e 4x + 3y − 10 = 0, che si incontrano in (1; 2).

La forma implicita ha un vantaggio rispetto a y = mx + q: comprende senza eccezioni anche le rette verticali, per le quali il coefficiente angolare non esiste.

### Cosa controllare

Se la tua equazione è scritta in forma esplicita, porta tutti i termini a primo membro prima di leggere i coefficienti. Attento soprattutto al segno di c.

In una stessa equazione a e b non possono essere entrambi nulli. Il calcolo riguarda soltanto il piano: nello spazio due rette possono essere sghembe, situazione che qui non compare. Con coefficienti decimali arrotondati, infine, due rette quasi parallele potrebbero risultare parallele.
