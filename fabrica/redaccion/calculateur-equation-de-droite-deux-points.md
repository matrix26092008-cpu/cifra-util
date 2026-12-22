---
tema: calc-recta-dos-puntos-fr
titulo: Fonction affine : retrouver a et b avec deux points
h1: Équation d'une droite passant par deux points : calculateur
titulo_seo: Équation de droite par deux points : calculateur en ligne
descripcion: Entrez les coordonnées de deux points pour obtenir l'équation de la droite, son coefficient directeur, l'ordonnée à l'origine et le point sur l'axe x.
entradilla: À partir de deux points d'un repère, obtenez l'équation réduite de la droite, les coefficients de la fonction affine et le tracé correspondant.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-22
---

Une droite qui n'est pas parallèle à l'axe des ordonnées représente une fonction affine. La connaître, c'est trouver deux nombres : le **coefficient directeur** et l'**ordonnée à l'origine**. Deux points suffisent pour les déterminer.

### La méthode au collège

Le coefficient directeur compare la variation verticale à la variation horizontale :

a = (y2 − y1) / (x2 − x1)

On remplace ensuite x et y par les coordonnées d'un des points pour isoler l'autre nombre : b = y1 − a·x1. La droite a alors pour équation y = a·x + b.

### Exemple détaillé

Prenons A(1 ; 2) et B(3 ; 8). Entre A et B, x augmente de 2 et y augmente de 6 : le coefficient directeur vaut **3**. Puis b = 2 − 3 × 1, soit **−1**. L'équation est y = 3x − 1.

La droite rencontre l'axe des abscisses lorsque 3x − 1 = 0, c'est-à-dire pour x égal à un tiers, environ 0,33. Sur votre copie, préférez la fraction à la valeur arrondie.

### Lire le graphique

Partez du point de l'axe vertical donné par b, avancez d'une unité vers la droite, puis montez de a unités, ou descendez si a est négatif. Avec (−2 ; 3) et (4 ; 0), vous obtenez a = −0,5 et b = 2 : la droite descend doucement et coupe l'axe horizontal en 4.

Deux cas particuliers méritent d'être testés. Avec (0 ; 0) et (4 ; 3), b est nul : il s'agit d'une fonction linéaire, de coefficient 0,75, qui traduit une situation de proportionnalité. Avec (1 ; 5) et (7 ; 5), la fonction est constante, égale à 5, et la droite ne croise jamais l'axe des abscisses.

### Quand aucun résultat n'apparaît

Si les deux abscisses sont identiques, la droite est verticale. Son équation s'écrit x = constante et elle ne correspond à aucune fonction : le calculateur affiche un message. Il en va de même si vous saisissez deux fois le même point, puisqu'une infinité de droites y passent.

L'outil ne rédige pas la démonstration à votre place et ne traite ni les systèmes d'équations ni l'intersection de deux droites. Servez-vous-en pour contrôler un calcul fait à la main, en comparant séparément a et b.
