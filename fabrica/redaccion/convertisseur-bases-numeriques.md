---
tema: calc-conversor-bases-numericas-fr
titulo: Lire un même entier en binaire, octal, décimal et hexadécimal
h1: Convertisseur de bases : binaire, octal, décimal, hexadécimal
titulo_seo: Convertisseur binaire, octal, décimal et hexadécimal
descripcion: Convertissez un entier entre les bases 2, 8, 10 et 16 et suivez la méthode : somme des puissances de la base ou divisions successives avec les restes.
entradilla: Saisissez un nombre, indiquez sa base de départ et celle d’arrivée ; les étapes du calcul sont détaillées.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

La valeur d’un nombre ne change pas quand on change de base : seule son écriture diffère. Chaque position correspond à une puissance de la base, comptée à partir de la droite et en commençant au rang zéro.

### Vers le décimal : additionner des puissances

Les quatre bits 1, 1, 0 et 1, écrits dans cet ordre, se lisent 8 + 4 + 0 + 1, soit 13. En hexadécimal, les chiffres au-delà de 9 sont des lettres : A vaut 10 et F vaut 15. Ainsi 2A représente 2 × 16 + 10 = 42, et la casse de la lettre saisie ne change rien. FF vaut 255, ce qui occupe huit bits tous à 1.

### Depuis le décimal : diviser encore et encore

On divise le nombre par la base d’arrivée, on note le reste, puis on recommence avec le quotient jusqu’à obtenir zéro. Les restes se lisent du dernier au premier. Faites l’essai avec 156 : en base 16, le premier reste vaut 12, donc C, et le second vaut 9. Le résultat se lit 9C.

### Passer d’une puissance de deux à l’autre

Entre les bases 2, 8 et 16, un raccourci existe. On groupe les bits par trois pour l’octal, par quatre pour l’hexadécimal, toujours en partant de la droite. Prenons le nombre octal dont les chiffres sont 7, 5 et 5 : le 7 donne les bits 1, 1, 1 et chaque 5 donne 1, 0, 1. Ces neuf bits, regroupés par quatre, forment 1ED en hexadécimal. La valeur décimale correspondante est 493.

### Le zéro et la grande limite

Zéro s’écrit 0 dans toutes les bases. À l’autre extrémité, l’outil accepte jusqu’à 4 294 967 295, qui s’écrit avec trente-deux bits à 1, ou FFFFFFFF en hexadécimal.

### Précautions de saisie

- Un chiffre doit toujours être inférieur à la base : un 2 en binaire ou un 8 en octal n’ont pas de sens.
- Des zéros placés à gauche ne modifient pas la valeur.
- Précisez la base dans vos réponses, car une même suite de chiffres désigne des nombres différents selon qu’elle est lue en base 2, 10 ou 16.

Seuls les entiers positifs ou nuls sont convertis. Les nombres à virgule, les entiers négatifs et leur codage en complément à deux, ainsi que les autres bases, sortent du champ de ce convertisseur. Il s’appuie sur les notions d’écriture d’un entier positif dans une base et de passage d’une représentation à une autre.
