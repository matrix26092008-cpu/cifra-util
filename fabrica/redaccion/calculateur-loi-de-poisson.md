---
tema: calc-distribucion-poisson-fr
titulo: Compter des événements rares avec la loi de Poisson
h1: Calculateur de la loi de Poisson : P(X = k) et cumuls
titulo_seo: Loi de Poisson : calculateur de P(X = k) et des cumuls
descripcion: Entrez la moyenne λ et le nombre k pour obtenir P(X = k), les probabilités cumulées, l’espérance, la variance et l’écart type, avec un graphique.
entradilla: Appels reçus, pannes ou défauts : quand vous connaissez le rythme moyen, la loi de Poisson donne la probabilité de chaque effectif.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-25
---

Vous savez qu’un standard reçoit en moyenne deux appels par tranche de temps. Quelle est la chance d’en recevoir exactement trois sur la prochaine ? C’est le type de question auquel répond ce calculateur.

### Le paramètre λ

Un seul nombre suffit : λ, la moyenne d’événements sur l’intervalle étudié. La formule s’écrit P(X = k) = e^(−λ)·λ^k/k!, et la loi a cette particularité commode que l’espérance et la variance valent toutes deux λ.

Attention à l’unité de temps ou d’espace. Si la moyenne est donnée par heure et que la question porte sur une autre durée, convertissez λ avant de calculer.

### Exemple : λ = 2 et k = 3

- Probabilité d’avoir exactement 3 événements : **0,18**.
- Au plus 3 : 0,86.
- Au moins 3 : 0,32.
- Écart type : 1,41.

Les cumuls « au plus » et « au moins » ne s’additionnent pas à 1, car le cas k = 3 figure dans les deux. Pour le complément strict, utilisez la ligne « plus de k ».

### Lire la consigne d’un exercice

La formulation décide de la ligne à retenir :

1. « exactement k » renvoie à P(X = k) ;
2. « au maximum k » correspond à P(X ≤ k) ;
3. « au moins k » désigne P(X ≥ k) ;
4. « strictement plus de k » signifie P(X > k).

Ainsi, avec λ = 4, la probabilité de n’observer aucun événement est de 0,02, tandis que celle d’en voir au moins un atteint 0,98.

### Quand λ grandit

Pour λ = 100, la valeur centrale k = 100 n’a plus qu’une probabilité de 0,04 et l’écart type monte à 10. Chaque effectif pris isolément devient peu probable, parce que la distribution s’étale sur un grand nombre de valeurs.

### Les hypothèses à contrôler

Le modèle suppose des événements indépendants, survenant à un rythme moyen constant. Il convient mal si les arrivées se produisent en grappes, si le rythme change nettement entre le matin et le soir, ou si un événement en provoque d’autres. Dans ces situations, le calcul reste exact sur le plan mathématique, mais il ne décrit plus ce que vous observez. Comparez la moyenne et la variance de vos relevés : un écart marqué entre les deux est un signal d’alerte.
