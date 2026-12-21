---
tema: calc-decimal-fraccion-fr
titulo: Écrire un nombre décimal sous forme de fraction irréductible
h1: Convertir un décimal en fraction, et une fraction en décimal
titulo_seo: Convertir un décimal en fraction irréductible et l’inverse
descripcion: Transformez un nombre décimal, fini ou périodique, en fraction irréductible, ou faites le trajet inverse avec nombre mixte et période. Exemples détaillés.
entradilla: Saisissez un décimal ou une fraction : l’outil simplifie, pose la division et repère la partie qui se répète.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Au cycle 4, on apprend à passer d’une écriture d’un nombre rationnel à une autre et à mettre une fraction sous forme irréductible. Ce convertisseur sert à vérifier ces deux gestes.

### La méthode pour un décimal fini

Vous comptez les chiffres après la virgule, vous écrivez le nombre sans virgule au numérateur et la puissance de 10 correspondante au dénominateur, puis vous divisez les deux par leur PGCD. Ainsi 0,71 devient **71/100** : le PGCD vaut 1, la fraction est donc déjà irréductible.

Un autre cas aboutit à **3/8** après une division par 125. La simplification est ici spectaculaire, ce qui montre l’intérêt de chercher le plus grand diviseur commun d’un seul coup plutôt que de réduire petit à petit.

### Et lorsque les chiffres se répètent ?

Notez la période entre parenthèses, par exemple 0,(3). On soustrait deux entiers, celui qui contient une période complète et celui qui précède la période, puis on divise par une suite de 9, suivie d’autant de zéros qu’il y a de chiffres fixes.

Pour 0,(3), on obtient 3 sur 9, soit **1/3**. Avec 0,(9), le résultat est 1/1 : ces deux écritures désignent le même nombre, **1**, sans la moindre approximation.

### Le sens inverse

Pour convertir une fraction, la division est posée jusqu’à ce qu’un reste revienne. Quelques cas à essayer :

- 1/7 : la période compte 6 chiffres et commence dès la virgule ;
- 1/6 : on lit 0,1(6), un chiffre fixe suivi d’un 6 répété ;
- 22/7 : partie entière 3, reste 1, donc 3 et 1/7 en nombre mixte ;
- -5/20 : après simplification par 5, -1/4, soit -0,25.

### Un exemple plus complet

Certains décimaux périodiques supérieurs à 1 donnent **137/110**, après une simplification par 9. En nombre mixte, cela fait 1 et 27/110 ; la valeur arrondie affichée est 1,25.

### Ce que l’outil ne fait pas

Un dénominateur égal à zéro n’a pas de sens : aucune conversion n’est possible. Le grand résultat est arrondi à deux décimales, conservez donc la fraction si vous poursuivez un calcul exact. Enfin, un nombre irrationnel, comme π, ne peut pas s’écrire sous forme de fraction : en saisir quelques chiffres revient à convertir une valeur tronquée. La calculatrice ne remplace pas la rédaction attendue dans un devoir, où il faut montrer les étapes.
