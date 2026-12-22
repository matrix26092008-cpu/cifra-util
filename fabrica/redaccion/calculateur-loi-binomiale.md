---
tema: calc-distribucion-binomial-fr
titulo: Loi binomiale : compter les succès d'une épreuve répétée
h1: Calculateur loi binomiale : probabilités et espérance
titulo_seo: Calculateur de loi binomiale : P(X = k) et cumulées
descripcion: Calculateur de loi binomiale ℬ(n, p) : P(X = k), P(X ≤ k), P(X ≥ k), espérance, variance et écart type, avec un diagramme en bâtons pour vérifier vos exercices.
entradilla: Indiquez le nombre d'épreuves, la probabilité de succès et la valeur de k. Vous obtenez la probabilité ponctuelle, les deux cumuls et les paramètres de la loi.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-22
---

Lorsqu'on répète une même épreuve de Bernoulli n fois, de manière indépendante, la variable X qui compte les succès suit la loi ℬ(n, p). Cette page fait les calculs que l'on mène d'ordinaire à la calculatrice, et les affiche ensemble.

### Ce que dit la formule

P(X = k) = C(n, k)·p^k·(1 − p)^(n − k)

Le coefficient binomial compte les chemins de l'arbre qui contiennent exactement k succès. Chacun de ces chemins a la même probabilité, donnée par le produit des deux puissances. On y ajoute l'espérance E(X) = n·p et la variance V(X) = n·p·(1 − p), dont la racine carrée donne l'écart type.

### Exemple : trois lancers et aucun pile

Vous lancez trois fois une pièce équilibrée et vous vous demandez quelle est la probabilité de n'obtenir aucun pile. Saisissez n = 3, p = 0,5 et k = 0. La réponse est d'environ 0,12. Comme zéro est la plus petite valeur possible, P(X ≤ 0) vaut la même chose, tandis que P(X ≥ 0) vaut 1,00 : c'est l'événement certain.

Son contraire, « au moins un pile », se déduit sans nouveau calcul long : il suffit de retrancher la première probabilité à 1.

### Traduire l'énoncé

- « exactement k » : lisez P(X = k)
- « au plus k » : lisez P(X ≤ k)
- « au moins k » : lisez P(X ≥ k)

Pour « strictement moins de k », lisez la ligne « au plus » avec k − 1. Pour « strictement plus de k », lisez « au moins » avec k + 1.

### Vérifier les conditions

Avant d'utiliser le résultat, justifiez le modèle comme vous le feriez sur une copie : deux issues à chaque épreuve, une probabilité de succès constante, des répétitions indépendantes et un nombre d'épreuves fixé d'avance. Un tirage sans remise dans une petite urne ne respecte pas ces conditions.

### Limites de l'outil

Le nombre d'épreuves doit être un entier positif, p se saisit entre 0 et 1 (et non en pourcentage), et k ne peut pas dépasser n. La page ne construit ni intervalle de fluctuation ni test : elle donne les probabilités, à vous de les interpréter. Les valeurs sont arrondies à l'affichage, et les plus minuscules passent en notation scientifique. Le diagramme en bâtons met votre valeur de k en évidence, ce qui permet de voir si elle se situe au cœur de la distribution ou dans l'une de ses extrémités.
