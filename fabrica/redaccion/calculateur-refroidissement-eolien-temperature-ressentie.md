---
tema: calc-sensacion-termica-viento-fr
titulo: Refroidissement éolien : le froid que le vent ajoute
h1: Refroidissement éolien : température ressentie par vent froid
titulo_seo: Refroidissement éolien : calcul de la température ressentie
descripcion: Calculez le refroidissement éolien à partir de la température de l'air en °C et de la vitesse du vent en km/h, avec la formule du service américain NWS.
entradilla: Indiquez la température et la vitesse du vent : l'outil estime le froid ressenti sur la peau et l'écart par rapport au thermomètre.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Par temps calme, l'air froid forme une fine couche isolante autour de la peau. Dès que le vent se lève, cette couche est balayée et le corps perd sa chaleur plus vite. Le refroidissement éolien traduit cet effet en une température équivalente, bien utile avant une randonnée hivernale ou une sortie en mer.

### Les données à fournir

Deux valeurs : la température en degrés Celsius et la vitesse du vent en kilomètres par heure. En interne, l'outil passe en °F et en mph, applique la formule du NWS, puis restitue le résultat en °C avec l'écart par rapport à la température saisie, ainsi que la valeur en °F.

### La formule

L'expression relie la température à la vitesse du vent élevée à la puissance 0,16, avec des coefficients fixes. Elle n'est définie que pour des températures de 50 °F ou moins et un vent supérieur à 3 mph ; en dehors de ces bornes, l'estimation perd sa fiabilité.

### Exemple à -10 °C

Avec **-10 °C et 30 km/h de vent**, la température ressentie est de **-19,49 °C**, soit **9,49 degrés** de moins que le thermomètre. Le résultat en °F est de -3,09.

### Comparaisons

- 0 °C et 10 km/h : -3,3 °C ressentis.
- 5 °C et 20 km/h : 1,08 °C.
- 10 °C et 5 km/h : 9,77 °C, c'est-à-dire 0,23 degré de moins seulement.
- -20 °C et 50 km/h : -35,37 °C, soit 15,37 degrés d'écart.
- -30 °C et 15 km/h : -41,37 °C.
- -50 °C et 80 km/h : -80,79 °C, le cas le plus extrême de nos vérifications.

### Ce que l'outil ne prend pas en compte

Le vent est supposé mesuré à environ 10 mètres du sol. Le soleil, l'humidité, vos vêtements et votre effort physique ne figurent pas dans le calcul. Entre des immeubles ou sur une crête, le vent réel peut s'éloigner de celui du bulletin. La valeur sert donc à comparer des conditions, pas à fixer un seuil de danger.

Par grand froid, habillez-vous en plusieurs couches, protégez les mains, les oreilles et le visage et consultez les consignes officielles de votre région. L'outil éclaire le risque ; c'est la prudence qui le réduit.
