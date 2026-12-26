---
tema: calc-raices-polinomio-fr
titulo: Factoriser un polynôme à partir de ses racines rationnelles
h1: Factoriser un polynôme de degré 3 ou 4 : calculatrice
titulo_seo: Factorisation d’un polynôme de degré 3 ou 4 en ligne
descripcion: Trouvez les racines rationnelles d’un polynôme à coefficients entiers de degré 3 ou 4 et obtenez sa factorisation, avec des exemples commentés pas à pas.
entradilla: La calculatrice teste les candidats rationnels, divise le polynôme par les facteurs trouvés et affiche ce qui reste.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Quand un polynôme à coefficients entiers possède une racine rationnelle r/q, écrite sous forme irréductible, r divise le terme constant et q divise le coefficient dominant. La liste des candidats est donc finie : il suffit de les essayer.

### La démarche

Chaque racine trouvée permet de diviser par (q·x − r), puis de recommencer sur le quotient, de degré plus petit. C’est la capacité « factoriser un polynôme dont une racine est connue », au programme de mathématiques expertes.

### Trois racines, dont une fraction

Pour 2x³ − 3x² − 11x + 6, les candidats ont un numérateur qui divise 6 et un dénominateur qui divise 2. Les racines sont -2, 0,5 et 3. La factorisation s’écrit :

**(x + 2)(2x − 1)(x − 3)**

Notez le facteur (2x − 1) : il garde le coefficient dominant et évite les fractions.

### Racine double et facteur commun

Le polynôme x³ − 3x² + 4 admet -1 et 2, cette dernière comptée deux fois : (x + 1)(x − 2)².

Avec 3x³ − 24, on sort d’abord le facteur 3. La seule racine rationnelle est 2, et il reste un trinôme du second degré : 3(x − 2)(x² + 2x + 4).

Quant à 4x⁴ − 4x², il donne 4x²(x − 1)(x + 1) : la racine 0 apparaît deux fois.

### Lire un résultat sans racine

L’affichage de 0 racine ne signifie pas que le polynôme est impossible à décomposer. Pour x⁴ + 4, aucun rationnel ne convient, pourtant il se scinde en deux facteurs du second degré. Au contraire, x³ − 2 ne se factorise pas avec des coefficients rationnels : sa racine réelle est irrationnelle.

### Limites

L’outil se limite aux degrés 3 et 4 et aux coefficients entiers. Si les vôtres sont décimaux, multipliez l’équation entière par une puissance de 10 : les racines restent les mêmes, mais le facteur global change. Il ne calcule ni les racines irrationnelles ni les racines complexes du quotient restant ; pour un trinôme, appliquez ensuite le discriminant. Saisissez les coefficients dans l’ordre décroissant, en écrivant un zéro pour chaque puissance absente.
