---
tema: calc-binomio-newton-fr
titulo: Développer (ax + b)ⁿ sans multiplier les parenthèses
h1: Calculatrice du binôme de Newton et triangle de Pascal
titulo_seo: Binôme de Newton : calculatrice et triangle de Pascal
descripcion: Développez (ax + b) à la puissance n, lisez la ligne du triangle de Pascal et obtenez le coefficient de xᵏ de votre choix, avec la somme des coefficients.
entradilla: Choisissez a, b, l’exposant n et le rang k : le terme recherché apparaît avec tout le développement.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Élever une somme à la puissance 5 en distribuant facteur après facteur est long et propice aux fautes de signe. La formule du binôme fournit directement chaque terme.

### L’écriture générale

(a·x + b)ⁿ = Σ C(n,k) · aᵏ · bⁿ⁻ᵏ · xᵏ, pour k allant de 0 à n.

Le nombre C(n,k) compte les manières de choisir k facteurs parmi n. Il se lit à la ligne n du triangle de Pascal, où chaque case est la somme des deux placées au-dessus.

### Un développement avec un signe négatif

Prenons a = 1, b = −2 et n = 5. Le coefficient binomial de rang 3 sur la ligne 5 vaut 10, et le coefficient de x³ est **40**. Dans le même développement, celui de x⁴ est −10, celui de x² vaut −80, celui de x vaut 80 et le terme constant est −32.

Les signes alternent parce que les puissances successives d’un nombre négatif changent de signe une fois sur deux.

### Ne pas confondre les deux coefficients

C(n,k) n’est le coefficient de xᵏ que lorsque a et b valent 1. Avec (2x + 3)³, le binomial de rang 2 est égal à 3, alors que le coefficient de x² est 36, car les facteurs a² et b interviennent aussi.

### Contrôler son résultat

En remplaçant x par 1, on obtient la somme de tous les coefficients, c’est-à-dire (a + b)ⁿ. Pour (2x + 3)³ elle vaut 125 ; pour (x + 1)¹⁰ elle atteint 1024, avec 11 termes et un coefficient central de 252. Si votre copie ne retrouve pas cette somme, un terme est erroné.

### Cas particuliers et bornes

Avec n = 0, le développement se réduit à 1. Si a est nul, il ne reste que la constante : (0x + 2)³ donne 8. La calculatrice accepte un exposant entier limité à 10, et des valeurs décimales pour a et b, par exemple 0,5. Le rang k doit rester compris entre 0 et n. Les exposants négatifs ou fractionnaires, qui conduiraient à des séries infinies, ne sont pas traités, pas plus que les sommes de trois termes.
