---
tema: calc-probabilidad-laplace-fr
titulo: A ou B, A et B : démêler les évènements indépendants
h1: Calculateur de probabilité d’une union et d’une intersection
titulo_seo: Probabilité union et intersection : calculateur en ligne
descripcion: À partir des cas favorables et possibles de deux évènements indépendants, obtenez P(A), son contraire, l’intersection, la réunion et le cas « aucun des deux ».
entradilla: Indiquez, pour chacun des deux évènements, le nombre d’issues favorables et le nombre d’issues possibles.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Dans un exercice de probabilités, tout se joue souvent sur un petit mot. « Et » n’appelle pas le même calcul que « ou », et « aucun » encore un autre. Cet outil affiche les différentes réponses côte à côte pour deux évènements indépendants.

### Les règles utilisées

Quand les issues sont équiprobables, la formule de Laplace donne P(A) = favorables / possibles. Ensuite :

- contraire : P(non A) = 1 − P(A) ;
- intersection, si A et B sont indépendants : P(A∩B) = P(A) × P(B) ;
- réunion : P(A∪B) = P(A) + P(B) − P(A∩B).

La soustraction dans la dernière ligne évite de compter deux fois les situations où les deux se réalisent.

### Un tirage commenté

Supposons A avec 2 cas favorables sur 6, et B avec 1 cas sur 2. On a P(A) = 33,33 % et P(B) = 50,00 %.

- les deux à la fois : 16,67 % ;
- au moins l’un des deux : 66,67 % ;
- exactement un : 50,00 % ;
- ni l’un ni l’autre : 33,33 %.

On vérifie que « au moins un » et « aucun » se complètent pour couvrir toutes les possibilités.

### D’autres configurations

Avec 13 favorables sur 52 pour A et 4 sur 52 pour B, l’intersection tombe à 1,92 %, alors que la réunion atteint 30,77 %. Deux évènements rares ont donc très peu de chances de survenir ensemble.

Un évènement certain, par exemple 6 sur 6, laisse l’intersection égale à la probabilité de l’autre : avec B à 1 sur 4, on trouve 25,00 %. Un évènement impossible, à l’inverse, annule l’intersection.

### Avant de vous fier au résultat

L’hypothèse d’indépendance est essentielle : la réalisation de A ne doit rien changer aux chances de B. Deux tirages successifs sans remise, par exemple, ne la respectent pas, et le produit des probabilités serait alors faux. Ne confondez pas non plus « indépendants » et « incompatibles » : deux évènements incompatibles ne peuvent pas se produire ensemble, de sorte que leur intersection est vide. Enfin, les nombres de cas doivent être entiers, et les favorables ne peuvent dépasser les possibles.
