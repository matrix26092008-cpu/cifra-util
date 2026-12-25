---
tema: calc-derivada-polinomio-fr
titulo: Dériver un polynôme puis écrire l’équation de la tangente
h1: Calculateur de dérivée d’un polynôme avec équation de la tangente
titulo_seo: Dérivée d’un polynôme et tangente : calculateur en ligne
descripcion: Saisissez les coefficients d’un polynôme et un point : obtenez la dérivée, le coefficient directeur et l’équation de la tangente, avec la méthode de première.
entradilla: En première, la dérivation sert d’abord à trouver la pente d’une courbe en un point. Cet outil détaille le passage du polynôme à sa tangente.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Vous entrez les coefficients du polynôme, du degré le plus élevé jusqu’à la constante, puis l’abscisse a du point de contact. Attention aux puissances absentes : elles se notent par un zéro, sinon tous les termes se décalent.

### La règle de dérivation

Chaque terme c·xᵏ devient k·c·xᵏ⁻¹ et la constante disparaît. On dérive donc terme par terme, sans formule plus compliquée. La tangente au point d’abscisse a s’écrit ensuite y = m·x + n, avec m = P′(a) pour la pente et n = P(a) − m·a pour l’ordonnée à l’origine.

### Exemple détaillé

Prenons P(x) = x³ − 3x + 2, soit la saisie « 1 0 -3 2 », et a = 2.

- La dérivée vaut P′(x) = 3x² − 3.
- La fonction en ce point : P(2) = 4.
- La pente : P′(2) = 9.
- L’ordonnée à l’origine : 4 − 9 × 2 = −14.

La tangente a donc pour équation **y = 9x − 14**. Pour vérifier rapidement, remplacez x par 2 : on retrouve bien 4, ce qui confirme que la droite passe par le point de la courbe.

### Lire le signe de la pente

Un coefficient directeur positif signale une courbe qui monte au voisinage du point, un coefficient négatif une courbe qui descend. Une pente nulle donne une tangente horizontale, situation à examiner quand on cherche un extremum, sans que cela suffise à elle seule : il faut étudier le changement de signe de la dérivée.

Les cas très simples servent de repères. Pour une constante comme 7, la dérivée est nulle et la tangente se confond avec la droite y = 7. Pour une fonction affine telle que 2x − 5, la tangente est la droite elle-même.

### Limites de l’outil

Il ne traite que les polynômes. Les quotients, les racines carrées, l’exponentielle ou les fonctions trigonométriques demandent d’autres règles et ne peuvent pas être saisis sous forme de liste de coefficients.

Il ne dresse pas non plus le tableau de variations et ne résout pas l’équation P′(x) = 0. Pour un devoir, rédigez les étapes : la valeur de P(a), celle de P′(a), puis seulement l’équation réduite. Un correcteur attend le raisonnement autant que le résultat final.
