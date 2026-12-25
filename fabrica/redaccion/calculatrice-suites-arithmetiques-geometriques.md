---
tema: calc-progresiones-fr
titulo: Suites arithmétiques et géométriques : terme et somme
h1: Calculatrice de suites arithmétiques et géométriques
titulo_seo: Suites arithmétiques et géométriques : la calculatrice
descripcion: Trouvez le terme de rang n et la somme des n premiers termes d’une suite arithmétique ou géométrique à partir du premier terme et de la raison choisie.
entradilla: Indiquez le premier terme, la raison, le rang et le type de suite. L’outil renvoie le terme demandé et le cumul jusqu’à ce rang.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

### Ajouter ou multiplier ?

Avant tout calcul, regardez comment on passe d’un terme au suivant. Si l’on ajoute toujours le même nombre, la suite est arithmétique, de raison d. Si l’on multiplie toujours par le même nombre, elle est géométrique, de raison q.

Les conventions de cet outil partent du rang 1 :

- arithmétique : a_n = a1 + (n − 1) × d, et S_n = n × (a1 + a_n) / 2 ;
- géométrique : a_n = a1 × q^(n − 1), et S_n = a1 × (q^n − 1) / (q − 1).

Si votre énoncé numérote à partir de u0, décalez le rang d’une unité avant de saisir.

### Deux exemples

Pour a1 = 3, d = 5 et n = 10, le dixième terme vaut **48,00** et la somme des dix termes 255,00.

Avec a1 = 2, q = 3 et n = 6, le sixième terme atteint 486,00, pour un total de 728,00. La croissance géométrique prend vite le dessus sur l’addition régulière.

### Raisons négatives, petites ou égales à 1

Une raison arithmétique négative donne une suite décroissante : en partant de 100 et en retirant 7 à chaque rang, le vingtième terme est −33,00, alors que la somme reste positive à 670,00.

Une raison géométrique de 0,5 divise chaque terme par deux : depuis 800, on arrive à 50,00 au cinquième rang, avec un cumul de 1 550,00. Une raison de −2 fait alterner les signes. Enfin, lorsque q vaut 1, la formule habituelle diviserait par zéro : la suite est constante et la somme se réduit à n × a1.

### La somme des entiers

En prenant a1 = 1, d = 1 et n = 100, on retrouve le total 5 050,00 des cent premiers entiers non nuls.

### Limites

Le rang doit être un entier au moins égal à 1. La calculatrice ne traite ni les suites définies par récurrence plus complexe, comme u(n+1) = a × u(n) + b, ni la limite de la somme quand n tend vers l’infini. Pour de très grands rangs en mode géométrique, les valeurs deviennent énormes et perdent en précision.
