---
tema: calc-inecuaciones-fr
titulo: Signe du trinôme : de l’inéquation à l’ensemble solution
h1: Inéquation du second degré : trouver l’ensemble des solutions
titulo_seo: Résoudre une inéquation du second degré : calculateur
descripcion: Résolvez une inéquation du premier ou du second degré : discriminant, racines, signe du trinôme et intervalles solutions écrits clairement, avec des exemples.
entradilla: Résoudre une inéquation revient à dire où une expression est positive ou négative. Les racines découpent la droite, le signe de a fait le reste.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
Vous saisissez les coefficients a, b, c de l’expression ax² + bx + c et le sens de la comparaison avec zéro. La réponse prend la forme d’un intervalle, d’une réunion d’intervalles, d’un point ou d’un ensemble vide.

### La méthode

On résout d’abord l’équation ax² + bx + c = 0 à l’aide du discriminant. Vient ensuite la règle des signes : en dehors des racines, le trinôme a le signe de a ; entre elles, il prend le signe contraire.

Si a est nul, l’inéquation n’est plus que du premier degré, et l’unique valeur charnière est −c/b.

### Un cas complet : x² − x − 6 > 0

Ici a = 1, b = −1 et c = −6. Le discriminant vaut 25, ce qui donne les racines -2 et 3. Comme a est positif, l’expression est strictement positive à l’extérieur de ces deux valeurs. On écrit les solutions ]−∞ ; -2[ ∪ ]3 ; +∞[, bornes exclues puisque l’inégalité est stricte.

Changez seulement le signe en « inférieur ou égal » avec x² − 5x + 6 et vous obtenez un segment : [2 ; 3], extrémités comprises.

### Les situations sans deux racines

- x² + 1 ≤ 0 : le discriminant est négatif (-4), l’expression reste toujours positive, donc aucune solution.
- x² + x + 1 > 0 : pour la même raison de signe, tout réel convient.
- x² − 4x + 4 ≤ 0 : la racine est double et seul x = 2 répond.
- x² − 4x + 4 > 0 : tous les réels sauf 2.

### Attention au signe de a

Avec −x² + 4 < 0, le coefficient dominant est négatif : le trinôme est donc négatif hors des racines, soit pour x < -2 ou x > 2. C’est l’erreur la plus facile à commettre quand on raisonne par habitude avec a positif.

Au premier degré, le piège équivalent apparaît avec −3x + 6 ≥ 0 : en divisant par un nombre négatif, le sens de l’inégalité se renverse et l’on trouve x ≤ 2.

### Limites

Le calculateur traite une seule inconnue et une comparaison à zéro. Ramenez d’abord tous les termes du même côté. Les racines irrationnelles sont affichées sous forme approchée, par exemple -0,41 et 2,41 pour x² − 2x − 1 : sur une copie, gardez l’écriture avec la racine carrée.
