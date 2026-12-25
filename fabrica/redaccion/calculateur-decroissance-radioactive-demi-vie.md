---
tema: calc-decroissance-radioactive
titulo: La demi-vie, horloge d’un noyau radioactif
h1: Demi-vie et décroissance radioactive : quantité restante et durée
titulo_seo: Demi-vie : calculer la décroissance radioactive en ligne
descripcion: Calculez la quantité d’un isotope restant après une durée donnée, le temps nécessaire pour l’atteindre et la constante radioactive à partir de la demi-vie.
entradilla: À chaque demi-vie, la moitié des noyaux présents se désintègre. Cette seule règle permet de prévoir ce qu’il reste d’un échantillon.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
La désintégration d’un noyau donné est imprévisible. Sur une population très nombreuse, en revanche, le comportement devient parfaitement régulier : au bout d’une durée T, appelée demi-vie ou période radioactive, il ne reste que la moitié de l’effectif de départ.

### La loi utilisée

La quantité restante s’écrit N = N0 × (1/2)^(t/T). N0 est la quantité initiale et t le temps écoulé, exprimé dans la même unité que T. La constante radioactive se déduit de la période par λ = ln 2 / T ; plus elle est grande, plus la décroissance est rapide.

### Exemple détaillé

Prenons un échantillon de 800 unités dont la demi-vie vaut 8, et attendons 24 dans la même unité de temps.

1. Le rapport 24 sur 8 montre que 3 demi-vies se sont écoulées.
2. La quantité est divisée par deux à trois reprises.
3. Il reste 100 unités, soit 12,5 % du total initial.
4. La part désintégrée atteint donc 700 unités.

Le calcul fonctionne aussi quand le rapport t/T n’est pas entier. Avec 100 unités, une période de 10 et une durée de 5, il subsiste 70,71 unités. On n’en a pas perdu le quart mais 29,29, car la courbe est exponentielle et non linéaire.

### Retrouver la durée

Le mode « temps » inverse la relation. Pour passer de 640 à 40 avec une demi-vie de 6, il faut 4 périodes, soit une durée de 24. Lorsque la cible n’est pas une puissance de deux, un logarithme intervient : descendre de 100 à 10 avec une période de 2 demande 6,64 unités de temps.

### Très longues durées

Le calcul fonctionne aussi avec des durées très longues. Prenons une demi-vie de 5730 ans : lorsqu’il ne reste que la moitié des noyaux de départ, il s’est écoulé 5730 ans. Il suffit d’exprimer le temps et la demi-vie dans la même unité.

Le modèle décrit une moyenne. Il devient grossier lorsqu’il ne reste que quelques noyaux, et il ne tient pas compte des éléments fils, eux-mêmes parfois radioactifs. Il ne renseigne pas non plus sur la dose reçue ni sur le danger, qui dépendent du type de rayonnement émis.
