---
tema: calc-notacion-cientifica-fr
titulo: Écrire les très grands et très petits nombres en notation scientifique
h1: Calculatrice de notation scientifique et chiffres significatifs
titulo_seo: Notation scientifique : calculatrice et conversion
descripcion: Ãcrivez un nombre dÃ©cimal en notation scientifique ou retrouvez-le depuis une mantisse et une puissance de 10, avec le dÃ©compte des chiffres significatifs.
entradilla: Saisissez un nombre, ou une mantisse et un exposant : la calculatrice donne l'autre écriture et compte les chiffres significatifs.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Au lieu d'aligner des zéros, la notation scientifique réduit un nombre à deux éléments : une mantisse comprise entre 1 et 10, et une puissance de 10 d'exposant entier relatif. Cette calculatrice fonctionne dans les deux sens et indique combien de chiffres significatifs compte la mantisse.

### Le raisonnement

Tout nombre x s'écrit m × 10 puissance k, avec 1 ≤ |m| < 10. L'exposant k est la partie entière du logarithme décimal de la valeur absolue de x ; la mantisse m est le quotient de x par 10 puissance k. Les chiffres de m sont les chiffres significatifs. Le programme de mathématiques du cycle 4 prévoit, en classe de troisième, de déterminer la notation scientifique d'un nombre et de s'en servir pour résoudre des problèmes.

### Exemples résolus

- **45 000** : mantisse 4,5, exposant 4, soit 2 chiffres significatifs.
- **300 000 000** : mantisse 3, exposant 8, un seul chiffre significatif.
- **7 000 000 000** : mantisse 7, exposant 9.
- **-602 200 000 000 000 000 000 000** : mantisse -6,02, exposant 23, avec 4 chiffres significatifs.
- **9,99** : aucun décalage, l'exposant vaut 0 et les 3 chiffres comptent.
- **10** : mantisse 1, exposant 1 ; **1** : exposant 0.

### Du format scientifique au nombre ordinaire

Dans le second mode, vous donnez la mantisse et l'exposant. Avec 45 et un exposant de 3, le résultat est 45 000,00 et la forme normalisée affichée est 4,5 × 10 puissance 4. Avec 0,5 et un exposant de 2, on obtient 50,00, c'est-à-dire 5 × 10 puissance 1. Avec -3,2 et 5, on obtient -320 000,00 ; avec 2,5 et 0, on reste à 2,50. Enfin, 4,5 avec l'exposant -4 donne une valeur si petite que, deux décimales seulement étant affichées, elle apparaît comme 0,00 alors que l'exposant -4 reste lisible.

### Limites

- Zéro n'a pas d'écriture scientifique, faute de logarithme.
- Les zéros terminaux d'un entier tel que 45 000 ne sont pas comptés comme significatifs ; s'ils le sont, écrivez la mantisse complète.
- Pour les nombres à très nombreux chiffres, la précision interne est limitée et les derniers chiffres peuvent être inexacts.
- L'outil n'arrondit pas à un nombre de chiffres que vous choisiriez et ne traite pas l'incertitude des mesures.
