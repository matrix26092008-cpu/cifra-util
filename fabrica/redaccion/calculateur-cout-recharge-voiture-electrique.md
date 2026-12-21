---
tema: calc-coste-carga-coche-electrico-fr
titulo: Estimer le coût de la recharge d'une voiture électrique
h1: Coût de recharge voiture électrique : calculez votre budget
titulo_seo: Coût de recharge voiture électrique : calcul par distance
descripcion: Calculez le coût de la recharge de votre voiture électrique sur une distance donnée, à partir de la consommation, du prix du kWh et des pertes de charge.
entradilla: Renseignez la distance, la consommation aux 100 km et le prix du kWh que vous payez : l'outil estime les kWh tirés du réseau et la dépense totale.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Budgéter l'électricité d'une voiture revient à multiplier deux quantités : l'énergie nécessaire pour rouler et le prix auquel vous l'achetez. L'outil effectue ce calcul et prend en compte, si vous le souhaitez, l'énergie perdue pendant la charge.

### Les informations à saisir

1. La **distance** en kilomètres.
2. La **consommation** de la voiture, en kWh aux 100 km.
3. Le **prix du kWh** : c'est vous qui l'indiquez, selon votre contrat ou votre borne. L'outil n'en propose aucun.
4. Les **pertes de charge**, en pourcentage. Ce champ est facultatif.

### La méthode

L'énergie tirée du réseau vaut km / 100 × consommation × (1 + pertes / 100). Le coût s'obtient en multipliant cette énergie par le prix du kWh. Les résultats affichent aussi le coût aux 100 km, le coût au kilomètre et les kWh réellement stockés dans la batterie.

### Exemple de trajet

Pour 50 km avec 18 kWh aux 100 km, à 0,25 € le kWh et sans perte, il faut **9 kWh** et la facture est de **2,25 €**. Aux 100 km, cela représente 4,50 €, soit environ 0,04 € le kilomètre. Le même calcul sur 100 km donne 18 kWh et 4,50 €.

### Une année de kilomètres

Pour 12 000 km, une consommation de 16 kWh aux 100 km et 10 % de pertes, le réseau fournit 2 112 kWh, dont 1 920 arrivent dans la batterie. Avec le prix saisi dans ce cas, le coût s'élève à **531,38 €**, soit 4,43 € aux 100 km.

### Cas limites

- Avec un prix du kWh égal à 0, le coût est nul, mais l'énergie demeure : 250 km à 18 kWh aux 100 km représentent 45 kWh.
- Avec 0 km, tout est nul, sauf le coût aux 100 km, qui reste calculable.
- Avec 500 km, 25 kWh aux 100 km, 0,2 € le kWh et 100 % de pertes, il faut 250 kWh au compteur, 125 kWh en batterie, pour 50 €.

### Limites de l'outil

Un seul prix du kWh est utilisé : si vous alternez entre domicile et bornes publiques, faites un calcul par situation. L'outil ne tient pas compte de la météo, de la vitesse ou du relief, qui modifient la consommation réelle. Prenez plutôt une consommation moyenne que vous avez relevée vous-même.
