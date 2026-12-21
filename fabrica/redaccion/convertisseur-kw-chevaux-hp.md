---
tema: calc-conversor-potencia-fr
titulo: Convertir des kW en chevaux-vapeur et en horsepower
h1: Convertisseur de kW, chevaux (ch) et horsepower (hp)
titulo_seo: Convertisseur kW, chevaux-vapeur et hp avec exemples
descripcion: Convertissez une puissance entre watts, kilowatts, chevaux-vapeur, hp mécaniques et électriques, avec la définition exacte de chaque cheval et des exemples.
entradilla: Saisissez une puissance, choisissez l'unité de départ et d'arrivée, et obtenez la même valeur en watts, kilowatts, chevaux et hp.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Une fiche technique française indique des kilowatts et des chevaux, une notice américaine des hp, et un moteur électrique peut afficher les deux. Les valeurs diffèrent parce que le « cheval » existe en plusieurs versions. Ce convertisseur ramène tout au watt et affiche toutes les équivalences en même temps.

### Les trois chevaux et le kilowatt

- **Cheval-vapeur métrique (ch, CV)** : 75 kgf·m/s, soit environ 735,5 W.
- **Horsepower mécanique (hp)** : 550 ft·lbf/s, environ 745,7 W.
- **Horsepower électrique** : 746 W.
- **Kilowatt** : 1000 W.

Le watt, égal à un joule par seconde, est l'unité SI de puissance décrite dans la brochure du BIPM. Pour les chevaux, l'annexe B.8 du guide NIST SP 811 donne les valeurs de référence.

### Calcul

La valeur saisie est multipliée par les watts de son unité puis divisée par ceux de l'unité d'arrivée, sans arrondi intermédiaire.

### Exemples chiffrés

- **100 kW** donnent 135,96 ch, 134,10 hp ou 134,05 hp électriques, et 100 000 W.
- **150 ch** donnent 110,32 kW (110 324,81 W), 147,95 hp et 147,89 hp électriques.
- **1 hp mécanique** vaut 745,70 W, 0,75 kW et 1,01 ch.
- **1 ch** vaut 735,50 W, 0,74 kW et 0,99 hp.
- **1 hp électrique** vaut 746,00 W.
- **1500 W** font 1,50 kW, 2,04 ch et 2,01 hp.
- **0 W** donnent 0 partout.

### Pourquoi l'écart compte

Entre ch et hp, l'écart avoisine un pour cent. Il est faible, mais une voiture de 150 ch développe un peu moins de 150 hp, puisque 1 ch équivaut à 0,99 hp. Quand une brochure parle seulement de « chevaux », vérifiez la définition utilisée avant de comparer.

### Limites

- Deux décimales sont affichées : les très petites valeurs peuvent apparaître comme 0,00.
- Les puissances négatives sont refusées.
- La puissance au moteur et celle aux roues ne sont pas identiques ; l'outil ne modélise pas les pertes de transmission.
- Les conditions de mesure, telles que l'altitude ou le carburant, ne sont pas traitées.
