---
tema: calc-combinatoria-fr
titulo: Dénombrer avec méthode : arrangements, combinaisons et factorielle
h1: Calculateur combinatoire : permutations et combinaisons
titulo_seo: Calculateur combinatoire : permutations et combinaisons
descripcion: Calculez factorielles, permutations, arrangements et combinaisons, avec ou sans répétition, et suivez des exemples rédigés du podium au tirage de numéros.
entradilla: Indiquez n et k, choisissez le type de dénombrement et obtenez la valeur exacte accompagnée de son écriture en factorielles.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-21
---

En terminale comme dans un jeu de société, la même difficulté revient : compter des possibilités trop nombreuses pour être écrites. Le dénombrement fournit des formules, à condition de reconnaître la bonne situation.

### Trois repères de vocabulaire

La **factorielle** n! est le produit des entiers de 1 à n, avec la convention 0! = 1. Un **arrangement** est une liste ordonnée d'éléments distincts. Une **combinaison** est une partie, c'est-à-dire un ensemble où l'ordre ne joue aucun rôle. Le calculateur ajoute les versions avec répétition : les k-uplets (n^k) et les combinaisons où un même élément peut être repris.

### Exemple : le podium, puis le tirage

Une course réunit 10 coureurs et vous cherchez le nombre de podiums possibles. Les médailles d'or, d'argent et de bronze ne sont pas interchangeables, et personne n'en reçoit deux. On calcule donc un arrangement :

V = n!/(n − k)!, soit avec n = 10 et k = 3 un total de 720.

Imaginez à présent un tirage de 6 numéros parmi 49. L'ordre de sortie des boules ne change pas la grille gagnante : il faut diviser par le nombre de manières de les ordonner, ce qui mène à C = n!/(k!·(n − k)!) et à 13 983 816 grilles.

### Et quand on répète ?

Pour un code de 4 chiffres, chaque position accepte n'importe lequel des 10 chiffres : 10^4, soit 10 000 codes. Pour répartir 2 choix entre 3 parfums, doublons autorisés et ordre ignoré, la formule (n + k − 1)!/(k!·(n − 1)!) donne 6.

### Lire l'affichage

Sous la valeur principale figure le détail du calcul, suivi du nombre de chiffres du résultat. Un tableau reprend les cinq dénombrements pour vos valeurs, ce qui permet de vérifier d'un coup d'œil qu'une hypothèse différente conduit à un tout autre ordre de grandeur.

### Ce que l'outil ne fait pas

Il exige des entiers positifs ou nuls, avec k au plus égal à n lorsqu'il n'y a pas de répétition, et n au moins égal à 1 lorsqu'il y en a une. Les très grandes valeurs sont refusées, et les résultats interminables passent en écriture scientifique. Enfin, il ne traite pas les contraintes du type « deux personnes doivent être voisines » : décomposez alors le problème en étapes, puis multipliez les nombres de choix successifs ou additionnez les cas disjoints.
