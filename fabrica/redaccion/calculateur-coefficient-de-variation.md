---
tema: calc-coeficiente-variacion-fr
titulo: Comparer la dispersion de deux séries d’échelles différentes
h1: Calculateur de coefficient de variation pour deux séries
titulo_seo: Coefficient de variation : calculateur pour deux séries
descripcion: Calculez la moyenne, l’écart type et le coefficient de variation de deux séries, en mode population ou échantillon, et voyez laquelle est la plus dispersée.
entradilla: Saisissez vos deux listes de valeurs : l’outil rapporte l’écart type de chacune à sa moyenne, ce qui rend la comparaison possible.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Un écart type de 2 est-il grand ? Impossible de répondre sans savoir autour de quelle valeur les données se situent. Le coefficient de variation règle la question en divisant la dispersion par la moyenne, puis en exprimant le résultat en pourcentage.

### Ce que calcule l’outil

Pour chaque série, trois étapes se succèdent :

- la moyenne x̄, somme des valeurs divisée par leur nombre n ;
- l’écart type σ, racine carrée de la moyenne des carrés des écarts à x̄ ;
- le coefficient CV = σ / x̄ × 100.

En choisissant le mode « échantillon », la somme des carrés est divisée par n − 1 au lieu de n. On note alors l’écart type s, qui n’est jamais inférieur à σ.

### Exemple détaillé

Prenons la série A : 2, 4, 4, 4, 5, 5, 7, 9. Sa moyenne vaut 5 et son écart type de population 2, d’où un CV de **40,00 %**.

La série B réunit 48, 49, 50, 51 et 52. Sa moyenne est de 50, son écart type de 1,41 et son CV de 2,83 %. Les deux écarts types semblent proches, pourtant A est, relativement à son niveau, bien plus éparpillée que B.

Passez en mode échantillon avec les mêmes listes : les écarts types montent à 2,14 et 1,58, et les coefficients à 42,76 % et 3,16 %.

### Deux situations instructives

Les séries 10, 20, 30 et 100, 200, 300 partagent le même CV de 40,82 %. Multiplier toutes les valeurs par un même facteur ne change donc rien au coefficient, ce qui permet de comparer des données exprimées dans des unités différentes.

À l’inverse, ajouter une constante le modifie. Entre 1 et 3 d’un côté, 101 et 103 de l’autre, l’écart type reste égal à 1, mais le CV passe de 50 % à 0,98 %.

### Précautions

Le coefficient n’a de sens que pour des grandeurs positives dont le zéro est un vrai zéro. Une moyenne nulle rend le quotient impossible, et le calculateur refuse les valeurs négatives. Il faut au moins deux nombres par série. Un CV élevé peut aussi venir d’une seule valeur extrême, comme dans la liste 0, 0, 0, 12, où il atteint 173,21 % : regardez toujours les données avant de conclure.
