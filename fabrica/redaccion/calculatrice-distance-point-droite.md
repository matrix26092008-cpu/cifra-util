---
tema: calc-distancia-punto-recta-fr
titulo: Projeté orthogonal et distance à une droite, pas à pas
h1: Distance d’un point à une droite : calculatrice et projeté
titulo_seo: Distance d’un point à une droite : calculatrice en ligne
descripcion: Calculez la distance entre un point et une droite d’équation ax + by + c = 0, ainsi que les coordonnées du projeté orthogonal, avec un exemple détaillé.
entradilla: Donnez l’équation cartésienne et les coordonnées du point : la calculatrice renvoie la distance et le pied de la perpendiculaire.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

La distance d’un point M à une droite est la plus courte de toutes les longueurs qui les séparent. Elle se mesure perpendiculairement, jusqu’au point H appelé projeté orthogonal.

### Les données attendues

La droite s’écrit ax + by + c = 0, et le point M a pour coordonnées (x0 ; y0). Le vecteur de coordonnées (a ; b) est normal à la droite : c’est lui qui donne la direction de MH.

On obtient :

**d = |a·x0 + b·y0 + c| / √(a² + b²)**

Puis, avec t = (a·x0 + b·y0 + c) / (a² + b²), le projeté est H(x0 − a·t ; y0 − b·t).

### Exemple : un résultat non entier

Soit la droite 5x + 12y − 7 = 0 et le point M(-3 ; -4). En remplaçant x et y, on trouve -70. La norme du vecteur normal vaut 13. La distance est donc 70 divisé par 13, soit environ **5,38**. Le projeté orthogonal a pour coordonnées approchées (-0,93 ; 0,97).

Le signe négatif de -70 indique seulement de quel côté de la droite se trouve le point ; la valeur absolue l’efface dans la distance.

### Droites parallèles aux axes

Si b = 0, comme pour x − 3 = 0, la droite est verticale. Depuis M(-2 ; 5), la distance vaut 5 et H est le point (3 ; 5). Si a = 0, comme pour 2y + 4 = 0, la droite est horizontale : depuis (7 ; 1), on obtient une distance de 3 et le projeté (7 ; -2).

### Point situé sur la droite

Avec 2x + y − 4 = 0 et M(1 ; 2), l’expression s’annule. La distance est 0 et le projeté se confond avec M : un moyen rapide de tester l’appartenance.

### Limites et conseils

Les coefficients a et b ne peuvent pas être tous les deux nuls, sans quoi l’égalité ne définit aucune droite. Si votre énoncé donne y = mx + p, réécrivez-le sous la forme mx − y + p = 0 avant de saisir. L’outil travaille dans un repère orthonormé du plan : il ne traite ni l’espace ni des axes d’unités différentes. Les valeurs affichées sont arrondies au centième, alors qu’une rédaction scolaire attend souvent la forme exacte avec la racine carrée.
