---
tema: calc-sistema-ecuaciones-3x3-fr
titulo: Un point, rien du tout, ou une infinité de triplets
h1: Système de 3 équations à 3 inconnues : résolution en ligne
titulo_seo: Système 3 équations 3 inconnues : solveur Gauss-Jordan
descripcion: Entrez les coefficients d’un système linéaire 3x3 et sachez s’il admet une solution, aucune ou une infinité, grâce à la méthode de Gauss-Jordan et aux rangs.
entradilla: Avant de chercher x, y et z, il faut savoir s’ils existent. Le solveur conclut en comparant le rang de la matrice et celui de la matrice augmentée.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
La méthode du pivot de Gauss-Jordan transforme le système par des opérations sur les lignes : permutation, multiplication par un réel non nul, ajout d’un multiple d’une autre ligne. L’ensemble des solutions reste inchangé.

### Trois issues
- Rang 3 pour les deux matrices : une solution unique.
- Matrice augmentée de rang supérieur : aucune solution.
- Rangs égaux mais inférieurs à 3 : une infinité.

### Solution unique
Le système x + y + z = 6, 2x − y + z = 3, x + 2y − z = 2 a pour solution **x = 1, y = 2, z = 3**. Un autre, 2x + y − z = 8, −3x − y + 2z = −11, −2x + y + 2z = −3, conduit à x = 2, y = 3, z = −1. Reportez toujours ces valeurs dans les équations de départ pour vérifier.

### Aucune solution
Si la même somme x + y + z doit valoir à la fois 1 et 2, c’est contradictoire. En ajoutant x − y = 0, on lit un rang de 2 contre 3 pour la matrice augmentée. De même, une ligne du type 0 = 1 suffit à conclure.

### Une infinité
Avec x + y + z = 3, x − y + z = 1 et 2x + 2z = 4, la troisième équation est la somme des deux premières : il reste 1 paramètre libre, et les solutions forment une droite. Trois équations proportionnelles à x + y + z = 1 laissent 2 paramètres, donc un plan.

### Vigilance
Des coefficients décimaux peuvent masquer une dépendance : les lignes (0,1 ; 0,2 ; 0,3), (0,4 ; 0,5 ; 0,6) et (0,7 ; 0,8 ; 0,9), avec les seconds membres 0,6, 1,5 et 2,4, donnent un système indéterminé. Quand les données viennent de mesures, un système presque dépendant rend la solution très sensible aux arrondis. L’outil ne traite que des équations linéaires ; un paramètre figurant dans l’énoncé doit recevoir une valeur numérique, et la discussion selon ce paramètre reste à rédiger à la main.
