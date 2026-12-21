---
tema: calc-fondo-indexado-rentabilidad-real-fr
titulo: Ce que votre fonds indiciel vaudra après l'inflation
h1: Calculateur de rendement réel d'un fonds indiciel et inflation
titulo_seo: Calculateur rendement réel fonds indiciel et inflation
descripcion: Estimez la valeur en euros d'aujourd'hui du capital d'un fonds indiciel avec versements mensuels, rendement et inflation annuels, et le taux réel exact.
entradilla: Saisissez capital de départ, versement mensuel, rendement, inflation et durée : vous obtenez le capital final et sa valeur en euros d'aujourd'hui.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Un solde qui grossit ne dit pas ce qu'il permettra d'acheter dans quelques années. Ce calculateur sépare les deux notions : le capital nominal atteint par votre fonds, puis sa valeur ramenée au pouvoir d'achat actuel.

### Les champs à remplir

- **capital de départ**, éventuellement nul ;
- **versement mensuel**, éventuellement nul ;
- **rendement annuel** supposé ;
- **inflation annuelle** supposée, qui peut aussi être négative ;
- **durée** en années.

Le rendement et l'inflation sont vos hypothèses. L'outil ne les propose pas et n'en recommande aucune.

### La mécanique

Le rendement annuel r est converti en taux mensuel équivalent : i = (1+r)^(1/12) − 1. Pour N = 12 × années mois, le capital final vaut C0·(1+i)^N + V·((1+i)^N − 1)/i, avec V le versement mensuel ; si i = 0, on garde C0 + V·N. On divise ensuite par (1+inflation) élevé à la puissance du nombre d'années pour obtenir la valeur en euros d'aujourd'hui.

Deux taux réels sont affichés. Le **taux approché** est la simple différence r − inflation, celle que décrit la Banque de France dans sa fiche sur les taux nominal et réel. Le **taux exact** s'écrit (1+r)/(1+inflation) − 1.

### Un exemple chiffré

Vous partez avec 5 000 €, versez 50 € par mois pendant 15 ans, pour un rendement de 2 % et une inflation de 4 %. Vous aurez versé 14 000,00 € au total ; le fonds atteint 17 200,17 €, mais cela ne représente que 9 550,64 € d'aujourd'hui. Le taux réel est négatif : −2,00 % en approximation, −1,92 % en calcul exact.

Cas le plus simple : 100 € placés 1 an à 5 %, avec 2 % d'inflation. Capital final de 105,00 €, soit 102,94 € en euros d'aujourd'hui, avec un taux réel de 3,00 % (approché) ou 2,94 % (exact).

### Quand l'approximation décroche

Plus les taux sont faibles, plus les deux formules se confondent. Avec un rendement de 100 % et une inflation de 50 %, la différence donne 50,00 % alors que le taux exact est de 33,33 %.

### Limites à connaître

- Le rendement est supposé identique chaque année ; un fonds réel fluctue.
- L'inflation est unique et constante sur toute la période.
- Les versements sont réguliers, du même montant.
- Frais de gestion, fiscalité et enveloppe d'investissement ne sont pas pris en compte.

Servez-vous du résultat pour comparer des scénarios, pas comme d'une prévision.
