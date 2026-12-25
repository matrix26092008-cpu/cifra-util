---
tema: calc-numeros-complejos-fr
titulo: Module, argument et opérations : le point sur les complexes
h1: Calculatrice de nombres complexes : module et argument
titulo_seo: Calculatrice de nombres complexes, module et argument
descripcion: Additionnez, multipliez ou divisez des nombres complexes et lisez le module, l’argument en degrés ou en radians et la forme trigonométrique du résultat.
entradilla: Saisissez la partie réelle et la partie imaginaire : la calculatrice donne le résultat sous forme algébrique, avec son module et son argument.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

### Du point du plan à la forme trigonométrique

Un nombre complexe z = a + bi se représente par le point de coordonnées (a ; b). Sa distance à l’origine est le **module**, √(a² + b²). L’angle entre l’axe des réels positifs et le segment qui mène au point est l’**argument**, donné ici dans l’intervalle allant de −180° exclu à 180° inclus. Avec ces deux informations, z s’écrit |z|(cos θ + i sin θ).

Pour z = 3 + 4i, le module vaut 5,00 et l’argument 53,13°, soit 0,93 radian.

### Les quatre opérations

Addition et soustraction se font composante par composante. Ainsi (3 + 2i) + (1 − 4i) donne 4 − 2i, de module 4,47 et d’argument −26,57°.

Pour le produit, on développe en utilisant i² = −1 : (ac − bd) + (ad + bc)i. Le produit (1 + i)(1 + i) vaut 2i, d’argument 90,00°.

Le quotient s’obtient en multipliant numérateur et dénominateur par le conjugué du diviseur. La division de 3 + 4i par 1 + 2i donne 2,20 − 0,40i, avec un module de 2,24.

### Attention au quadrant

Calculer seulement arctan(b/a) conduit à des erreurs : le signe de a et celui de b comptent séparément. Le nombre −4 a pour argument 180,00°, et non 0°. De même, −1 + i√3 se situe dans le deuxième quadrant, à 120,00°, avec un module de 2,00.

### Ce que l’outil ne fait pas

- Le nombre nul a un module égal à zéro mais aucun argument : la valeur d’angle n’a alors pas de sens.
- Diviser par 0 + 0i est impossible.
- Les résultats sont arrondis à deux décimales ; une valeur exacte comme √5 apparaît sous forme approchée. Sur une copie, conservez les radicaux et les multiples de π lorsque l’énoncé les demande.
- Les racines n-ièmes et les puissances élevées ne sont pas proposées ; la forme exponentielle |z|e^(iθ) s’écrit en revanche directement à partir des deux valeurs affichées.
