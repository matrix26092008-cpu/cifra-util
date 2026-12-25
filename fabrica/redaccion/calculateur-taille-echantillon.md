---
tema: calc-tamano-muestra-fr
titulo: Dimensionner une enquête avant de la lancer
h1: Calculateur de taille d’échantillon : proportion ou moyenne
titulo_seo: Taille d’échantillon : calculateur proportion et moyenne
descripcion: Indiquez le niveau de confiance et la marge d’erreur pour connaître l’effectif à interroger, avec ou sans correction pour une population finie.
entradilla: Combien de personnes interroger, ou combien de pièces contrôler ? La réponse dépend surtout de la précision que vous exigez.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-25
---

Le programme de statistique des BTS demande de déterminer l’effectif nécessaire pour atteindre une précision donnée. Le calculateur applique ce raisonnement aux deux situations courantes.

### Proportion ou moyenne ?

Pour un pourcentage, par exemple la part de clients satisfaits, on part de n0 = z²·p(1−p)/e². Pour une grandeur mesurée, comme une durée ou un poids, la formule devient n0 = z²·σ²/e². Le coefficient z traduit la confiance choisie : 1,96 à 95 %, 2,58 à 99 %.

Lorsque la population totale N est connue, on ajuste ensuite : n = n0/(1 + (n0 − 1)/N). On arrondit toujours à l’entier supérieur.

### Une proportion dont on a une idée

Vous pensez que la réponse « oui » tournera autour de 65 %. Avec une confiance de 95 % et une marge de 10 points, le calcul donne environ 87,39, soit **88 personnes**. Sans aucune estimation préalable, prenez p = 50 : c’est la valeur la plus prudente.

### L’effet de la population

Fixons la confiance à environ 95,45 %, la marge à 10 points et p à 50. Pour une population très grande, il faudrait 100 réponses. Pour un ensemble de 1 000 individus, la correction ramène le besoin à **91**. Plus la population est petite par rapport à l’effectif de base, plus cet allègement pèse.

### Le cas d’une moyenne

Avec un écart type supposé de 20 et une erreur tolérée de 10 unités à 95 %, la valeur calculée est d’environ 15,37, donc 16 mesures. L’écart type vient en général d’une étude passée ou d’un petit essai préliminaire.

### Ce qu’il faut prévoir en plus

- Les non-réponses : sollicitez davantage de monde que le nombre affiché.
- La manière de tirer l’échantillon. La formule suppose un tirage aléatoire ; des volontaires recrutés au hasard des rencontres ne le remplacent pas.
- Les comparaisons entre sous-groupes, qui réclament chacune leur propre effectif.
- Les très petits échantillons et les proportions proches de 0 ou de 100 %, pour lesquels l’approximation normale devient peu fiable.

Resserrer la marge coûte vite cher, puisqu’elle intervient au carré au dénominateur. Testez plusieurs valeurs avant d’arrêter votre protocole, et notez celle que vous retenez avec sa justification.
