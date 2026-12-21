---
tema: calc-descuento-y-recargo-precio-fr
titulo: Remises et majorations en chaîne : pourquoi on n'additionne pas
h1: Calculateur de remises successives et de majorations
titulo_seo: Calculateur de remises successives et majorations en %
descripcion: Enchaînez jusqu'à quatre remises ou majorations en pourcentage et suivez le prix final étape par étape, comparé à l'erreur d'additionner les pourcentages.
entradilla: Une remise de 20 % suivie d'une autre de 10 % ne fait pas 30 %. L'outil vous montre le prix après chaque étape et l'écart avec le calcul par addition.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Soldes, remise fidélité, frais de livraison, option payante : les pourcentages s'empilent sur une même étiquette et l'on est tenté de les additionner. Le résultat est faux, parfois de peu, parfois beaucoup. Ce calculateur applique les pourcentages un par un, dans l'ordre où vous les saisissez, et vous montre chaque prix intermédiaire. Vous pouvez enchaîner jusqu'à quatre étapes, chacune étant une remise ou une majoration. Les taxes ne sont pas incluses.

### Le principe

Chaque pourcentage porte sur le prix obtenu à l'étape précédente, et non sur le prix de départ. Une remise multiplie le prix par un moins le taux divisé par 100 ; une majoration par un plus ce taux. C'est la logique du coefficient multiplicateur, enseignée au collège. La variation totale est le rapport entre prix final et prix de départ, moins un, multiplié par 100.

### Cas concrets

**Deux remises.** Un article à 200 € avec 20 % puis 10 % de remise revient à 144 €, soit 56 € de moins et une baisse de 28 %. En additionnant, on croirait à 30 % et à 140 € : quatre euros d'écart.

**Majoration puis remise.** Sur 100 €, une hausse de 10 % suivie d'une baisse de 10 % ne ramène pas à 100 € mais à 99 €. Sur 80 €, une remise de 25 % puis une majoration de 5 % donnent 63 €, soit moins 21,25 %, alors que l'addition suggérait moins 20 % et 64 €.

**Le cas extrême.** Avec 1 000 €, une remise de 50 % suivie d'une majoration de 100 % ramène exactement à 1 000 €. En additionnant les taux, on aurait obtenu 1 500 €.

**Quatre étapes.** À partir de 100 €, trois majorations de 12,7 %, 17,6 % et 17,1 %, puis une remise de 3 % mènent à 150,54 €, une hausse de 50,54 %. L'addition donnerait 144,40 €.

Pour un seul pourcentage, les deux méthodes concordent : 49,99 € majorés de 15 % font 57,49 €. Et une remise de 100 % sur 59,9 € laisse un prix nul.

### Ce qu'il faut savoir

- L'ordre des étapes change les prix intermédiaires, mais pas le prix final.
- Les montants sont arrondis au centime.
- Aucun impôt ni taxe n'est ajouté ; un prix TTC doit être saisi tel quel.
- L'outil ne vérifie pas si une remise est réellement appliquée en magasin.

L'approche s'appuie sur le programme de mathématiques du cycle 4, qui demande de rendre compte d'une hausse ou d'une baisse en pourcentage au moyen d'un coefficient multiplicateur.
