---
tema: calc-ecuacion-primer-grado-fr
titulo: Des x des deux côtés : une solution, aucune ou une infinité
h1: Équation du premier degré ax + b = cx + d : la résoudre
titulo_seo: Équation ax + b = cx + d : calculateur de la solution
descripcion: Résolvez une équation du premier degré avec l’inconnue dans les deux membres et repérez les cas sans solution ou vérifiés par tous les nombres réels.
entradilla: Entrez les quatre coefficients pour obtenir la solution, ou savoir pourquoi il n’y en a pas exactement une.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Résoudre ax + b = cx + d revient à rassembler les termes en x d’un côté et les nombres de l’autre. On soustrait cx puis b, et il reste :

**(a − c)·x = d − b**

Tout se joue ensuite sur la valeur de a − c.

### Cas ordinaire

Avec 5x + 3 = 2x + 12, on a a − c = 3 et d − b = 9, donc x = 3. Pour contrôler, remplacez dans chaque membre : on trouve 18 à gauche comme à droite. Cette substitution prend quelques secondes et détecte la plupart des erreurs de signe.

Le signe négatif mérite attention dans 2x + 7 = 5x − 2. Ici a − c = -3 et d − b = -9. Le quotient de deux négatifs est positif : x = 3, et les deux membres valent 13.

Une solution peut aussi être une fraction. L’équation 3x = 1 donne x = un tiers, affiché 0,33 après arrondi ; en copie, écrivez la fraction. Avec 0,5x + 4 = -1,5x, on obtient x = -2.

Enfin, une solution nulle reste une solution : 7x = 2x n’est vraie que pour x = 0. Diviser les deux membres par x ferait disparaître ce résultat.

### Quand les x s’annulent

Si a = c, l’inconnue s’élimine et il ne reste qu’une comparaison entre b et d.

- 4x + 1 = 4x + 6 conduirait à 1 = 6 : c’est faux pour tout nombre, l’équation n’a aucune solution.
- 3x − 2 = 3x − 2 est une identité : chaque réel convient.
- 0x + 5 = 0x + 5, soit simplement 5 = 5, admet également une infinité de solutions.

Dans le résultat, le nombre de solutions noté -1 sert de code pour « infinité » ; il ne faut pas le lire comme une valeur de x.

### Du problème à l’équation

Pour comparer deux formules composées d’une part fixe et d’une part proportionnelle, posez b et d comme parts fixes, a et c comme coefficients. La solution est la quantité pour laquelle les deux formules coïncident. Vérifiez alors qu’elle a un sens : une quantité d’objets négative ou fractionnaire peut être juste algébriquement et inutilisable dans la situation.

### Périmètre

Le calculateur ne traite ni x², ni x au dénominateur, ni les inéquations. Développez d’abord les parenthèses et réduisez chaque membre avant de saisir a, b, c et d.
