---
tema: calc-esperanza-matematica-fr
titulo: Résumer une loi de probabilité en trois nombres
h1: Calculateur d’espérance, de variance et d’écart type
titulo_seo: Calcul d’espérance et de variance d’une variable aléatoire
descripcion: Saisissez les valeurs d’une variable aléatoire discrète et leurs probabilités pour obtenir espérance, variance et écart type, avec exemples de première.
entradilla: Valeurs d’un côté, probabilités de l’autre : vous obtenez la moyenne théorique de la variable et la mesure de sa dispersion.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Cet outil suit les notions de la spécialité mathématiques de première générale. Pour une variable aléatoire discrète X, il applique :

1. **E(X) = Σ x·p**, la somme de chaque valeur multipliée par sa probabilité ;
2. **V(X) = Σ (x − E(X))²·p**, la moyenne pondérée des carrés des écarts ;
3. **σ = √V(X)**, l’écart type, exprimé dans la même unité que X.

### Exemple : quatre issues

La variable prend les valeurs 0, 1, 2 et 3 avec les probabilités 1/8, 3/8, 3/8 et 1/8. L’espérance est de 1,50 et la variance de 0,75, ce qui conduit à un écart type de 0,87. La moyenne des carrés vaut 3,00 : en lui retirant le carré de 1,50, vous retrouvez la variance.

### Interpréter les sorties

L’espérance n’est pas forcément une valeur que X peut prendre. Un dé équilibré à six faces a pour espérance 3,50, avec une variance de 2,92 et un écart type de 1,71.

Une variable valant 0 ou 1, la seconde avec la probabilité 0,3, donne E(X) = 0,30, V(X) = 0,21 et σ = 0,46.

Dans le contexte d’un jeu, le signe de l’espérance renseigne sur le gain moyen. Si X vaut −1 le plus souvent et 35 avec une probabilité d’environ 0,03, l’espérance est de −0,03 : à la longue, la partie est légèrement perdante. La variance de 34,08 signale pourtant des résultats très étalés.

À l’inverse, une variable qui vaut toujours 7 a une espérance de 7,00 et une dispersion nulle.

### Avant de valider la saisie

Chaque probabilité doit être comprise entre 0 et 1, et leur somme doit faire 1. Gardez le même ordre dans les deux listes, sans quoi les produits associent une valeur à la mauvaise probabilité. Avec 10, 20 et 30 affectés de 0,2, 0,5 et 0,3, vous devez lire 21,00 pour l’espérance, 49,00 pour la variance et 7,00 pour l’écart type.

Le calculateur se limite à un nombre fini de valeurs saisies une par une. Il ne traite pas les lois à densité et ne déduit pas les probabilités à partir d’un énoncé : ce travail de modélisation reste le vôtre. Il ne remplace pas non plus une série statistique observée, où l’on raisonne sur des effectifs.
