---
tema: calc-vertice-parabola-fr
titulo: Axe de symétrie et sommet : la méthode de première
h1: Calculateur du sommet d’une parabole et de son axe de symétrie
titulo_seo: Sommet d’une parabole : calculateur et forme canonique
descripcion: Trouvez le sommet et l’axe de symétrie de y = ax² + bx + c, ou retrouvez l’équation d’une parabole à partir de son sommet et d’un autre point connu.
entradilla: Deux formules suffisent pour situer le point le plus haut ou le plus bas d’une parabole. Le calculateur fonctionne aussi à rebours.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Une fonction du second degré, avec a non nul, se représente par une parabole. Son sommet S a pour coordonnées h = −b/(2a) et k = c − b²/(4a). La droite verticale x = h est l’axe de symétrie : deux points situés à égale distance de cette droite ont la même ordonnée.

### Forme canonique

Une fois S connu, l’expression se réécrit a(x − h)² + k. Cette écriture montre immédiatement le comportement de la fonction. Lorsque a est positif, le carré ne peut qu’ajouter à k, qui est donc un minimum. Lorsque a est négatif, k devient au contraire un maximum.

### Exemple à partir des coefficients

Soit 3x² + 6x + 5. L’abscisse du sommet est −6 divisé par 6, donc −1. En remplaçant x par −1, on obtient 3 − 6 + 5, soit 2. Le sommet est **S(−1 ; 2)**, et il s’agit d’un minimum puisque a vaut 3.

Conséquence utile : ce minimum étant positif, la courbe ne coupe jamais l’axe des abscisses.

### Retrouver l’équation

Si l’énoncé donne le sommet et un point de la courbe, le seul inconnu est a = (y₁ − k)/(x₁ − h)².

Avec S(−2 ; 5) et le point (0 ; 1), le numérateur vaut −4 et le dénominateur 4, d’où a = −1. En développant −(x + 2)² + 5, on arrive à −x² − 4x + 1. La constante correspond bien à l’ordonnée du point choisi en zéro.

### Points de vigilance

- Une valeur de a égale à zéro donne une droite : il n’existe alors aucun sommet.
- Le point fourni pour reconstruire la courbe ne doit pas avoir la même abscisse que S, faute de quoi la division est impossible.
- Une erreur fréquente consiste à oublier le signe moins dans −b/(2a), surtout quand b est lui-même négatif.

L’outil ne calcule ni le discriminant ni les racines et ne trace pas de tableau de variations. Vous pouvez toutefois le déduire du signe de a et de la valeur de h : la fonction change de sens une seule fois, précisément au sommet. Les coefficients décimaux sont acceptés ; avec 0,5x² − 3x, par exemple, on trouve h = 3 et k = −4,5.
