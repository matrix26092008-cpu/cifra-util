---
tema: calc-distancia-punto-medio-fr
titulo: Longueur d'un segment et coordonnées de son milieu
h1: Distance entre deux points et milieu d’un segment
titulo_seo: Distance entre deux points et milieu : calculatrice
descripcion: Saisissez les coordonnées de deux points du plan pour obtenir la longueur du segment, les écarts en abscisse et en ordonnée et les coordonnées du milieu.
entradilla: Deux points repérés par leurs coordonnées suffisent pour connaître la longueur qui les sépare et la position exacte du milieu.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Dans un repère orthonormé, le segment [AB] forme l'hypoténuse d'un triangle rectangle dont les côtés sont parallèles aux axes. Toute la méthode découle de cette figure.

### Ce que l'on calcule

L'écart horizontal s'obtient en retranchant l'abscisse de A de celle de B, et l'écart vertical en faisant de même avec les ordonnées. Le théorème de Pythagore donne alors :

**AB = √(Δx² + Δy²)**

Le milieu I se trouve autrement : chacune de ses coordonnées est la moyenne des coordonnées correspondantes de A et de B. Ici on additionne avant de diviser par 2, on ne soustrait pas.

### Exemple rédigé

Soit A(−8 ; 0) et B(7 ; 8).

- Écart en abscisse : 15
- Écart en ordonnée : 8
- Distance AB : **17,00**
- Milieu I : (−0,50 ; 4,00)

Sur votre copie, écrivez d'abord la formule littérale, remplacez ensuite les lettres par les valeurs en gardant les parenthèses autour des nombres négatifs, puis concluez par une phrase.

### Vérifier sans refaire le calcul

Le milieu doit être placé entre les deux points : son abscisse est comprise entre celles de A et de B, et il en va de même pour l'ordonnée. La distance, elle, n'est jamais négative et elle ne peut pas être plus petite que le plus grand des deux écarts. Avec 15 et 8, un résultat inférieur à 15 signalerait une erreur.

Inverser A et B change le signe des écarts mais ni la longueur ni le milieu. Si les deux points sont confondus, la distance vaut 0,00.

### Valeurs exactes et arrondis

Pour A(1 ; 1) et B(2 ; 2), l'affichage indique 1,41. La valeur exacte est la racine carrée de 2 : conservez-la sous cette forme si l'énoncé ne demande pas d'approximation.

### Domaine d'application

La formule suppose des axes perpendiculaires gradués avec la même unité. Elle mesure la ligne droite, pas un trajet sur une route ni une distance sur la sphère terrestre. Les coordonnées saisies doivent rester comprises entre moins un million et un million.
