---
tema: calc-redondeo-fr
titulo: Décimales ou chiffres significatifs : choisir et vérifier
h1: Arrondir aux chiffres significatifs ou aux décimales, avec l’erreur
titulo_seo: Arrondir aux chiffres significatifs : calcul et erreur
descripcion: Arrondissez un nombre aux décimales voulues ou aux chiffres significatifs, puis lisez l’erreur absolue, l’erreur relative et l’écriture scientifique obtenue.
entradilla: Arrondir, c’est remplacer un nombre par un voisin plus simple. Encore faut-il savoir à quel rang couper et ce que l’on perd au passage.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
Deux consignes reviennent souvent dans les exercices, et elles ne disent pas la même chose. Demander des **décimales** fixe le nombre de chiffres après la virgule. Demander des **chiffres significatifs** compte à partir du premier chiffre différent de zéro, quelle que soit sa place.

### La règle appliquée

On repère le dernier rang conservé, puis on regarde le chiffre qui le suit. S’il vaut 5 ou davantage, on augmente d’une unité la valeur absolue ; sinon, on la laisse telle quelle. Les nombres négatifs suivent ce même principe : situé à mi-chemin entre -2 et -3, un nombre arrondi à l’unité donne -3.

La calculatrice indique ensuite deux écarts :

- l’erreur absolue, distance entre la valeur arrondie et la valeur de départ ;
- l’erreur relative, qui divise cette distance par la valeur absolue du nombre initial.

### Exemple avec deux chiffres significatifs

Partons du nombre entier écrit avec les chiffres 1, 2, 3, 4 et 5 à la suite. Les deux premiers, 1 et 2, sont conservés. Le suivant est un 3, on n’ajoute donc rien et les rangs restants deviennent des zéros : on obtient 12 000.

L’erreur absolue vaut 345. Rapportée à la valeur de départ, elle représente environ 0,03. La borne théorique pour ce rang est de 500, soit une demi-unité du dernier rang gardé : l’écart observé reste bien en dessous. En écriture scientifique, l’exposant de 10 est alors 4.

### Les zéros qui comptent

Avec trois chiffres significatifs, un nombre très légèrement inférieur à 10 peut devenir 10,0. Le zéro écrit après la virgule n’est pas décoratif : il annonce la précision retenue. De la même façon, 5,0300 ramené à quatre chiffres significatifs s’écrit 5,030, sans aucune erreur puisque la valeur ne change pas.

Pour un très petit nombre, les zéros de tête ne comptent pas : ils ne servent qu’à placer la virgule. En notation scientifique ils disparaissent au profit d’un exposant négatif, par exemple -3 quand le premier chiffre utile se trouve au rang des millièmes.

### Ce qu’il faut garder en tête

Lorsque le nombre saisi est zéro, l’erreur relative n’a pas de sens, faute de pouvoir diviser. Un entier arrondi comme 1000 laisse aussi planer un doute sur le nombre de chiffres réellement significatifs ; l’écriture scientifique le lève. Enfin, évitez d’arrondir à chaque étape d’un long calcul : les écarts s’accumulent. Gardez toute la précision et n’arrondissez qu’au résultat final.
