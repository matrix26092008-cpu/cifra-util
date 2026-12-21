---
tema: calc-fracciones-fr
titulo: Simplifier et combiner des fractions avec le PGCD
h1: Calculateur de fractions : simplifier et opérer facilement
titulo_seo: Calculateur de fractions : simplifier et calculer le PGCD
descripcion: Simplifiez une fraction, additionnez, soustrayez, multipliez ou divisez des fractions. Résultat simplifié, en écriture décimale et en nombre mixte.
entradilla: Saisissez numérateurs et dénominateurs, choisissez l'opération et lisez la fraction simplifiée, sa valeur décimale, le nombre mixte et le PGCD employé.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Au collège, on apprend à simplifier une fraction, puis à additionner, multiplier et diviser. Cet outil effectue ces opérations à votre place et présente le résultat sous trois formes, afin que vous puissiez le confronter à votre propre calcul.

### Ce que vous devez renseigner

Commencez par choisir l'opération : simplifier, additionner, soustraire, multiplier ou diviser. Entrez ensuite le numérateur et le dénominateur de la première fraction, puis ceux de la seconde si l'opération en demande deux. Un dénominateur nul est refusé, et pour une division, le numérateur de la seconde fraction ne peut pas être nul non plus.

### Les formules appliquées

- Addition : a/b + c/d = (a·d + c·b)/(b·d)
- Multiplication : a/b × c/d = (a·c)/(b·d)
- Division : a/b ÷ c/d = (a·d)/(b·c), avec c différent de 0
- Simplification : on divise numérateur et dénominateur par leur **PGCD**

Le signe reste au numérateur : saisir -4/-8 donne 1/2, jamais un dénominateur négatif.

### Un exemple détaillé

Prenons 2/3 + 5/4. On écrit (2·4 + 5·3)/(3·4) et l'on obtient **23/12**. Les nombres 23 et 12 n'ont pas d'autre diviseur commun que 1 ; le PGCD vaut donc 1 et la fraction est déjà irréductible. En écriture décimale, cela fait 1,92 ; en nombre mixte, 1 et 11/12.

### D'autres cas à tester

- 6/9 devient 2/3 avec un PGCD de 3.
- 63/14 devient 9/2 avec un PGCD de 7, soit 4,5 ou 4 et 1/2.
- 1/2 + 1/2 donne 1 : la somme brute est 4/4, de PGCD 4.
- 2/3 ÷ 3/4 donne 8/9, soit environ 0,89.
- 1/2 ÷ (-3/4) donne -2/3, environ -0,67.
- 0/5 donne 0, avec un dénominateur égal à 1.

### Points de vigilance

La valeur décimale est arrondie à deux chiffres : un résultat comme 1/8 s'affiche donc arrondi. Pour un calcul exact, fiez-vous à la fraction. L'outil n'accepte que des nombres entiers au numérateur comme au dénominateur ; si votre exercice contient des décimaux, transformez-les d'abord en fractions.

Servez-vous du résultat pour contrôler vos étapes, non pour les éviter : en classe, la démarche compte autant que la réponse.
