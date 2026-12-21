---
tema: calc-consumo-combustible-conversion-fr
titulo: Consommation de carburant : passer des l/100 km aux mpg
h1: Convertisseur de consommation : l/100 km, km/l et mpg
titulo_seo: Convertisseur de consommation l/100 km, km/l et mpg
descripcion: Convertissez une consommation en litres aux 100 km, en kilomètres par litre ou en miles par gallon américain, avec des facteurs exacts et des exemples.
entradilla: Une fiche technique américaine parle de mpg, votre voiture affiche des l/100 km. Cet outil fait le pont entre les trois unités les plus courantes.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Lire un essai de voiture publié outre-Atlantique, comparer un modèle importé ou suivre un forum en anglais oblige tôt ou tard à jongler entre deux manières de mesurer la consommation. En France, on compte les litres brûlés pour 100 km : plus le chiffre est petit, plus la voiture est sobre. Aux États-Unis, on compte les miles parcourus avec un gallon : plus le chiffre est grand, mieux c'est. Les deux échelles vont donc en sens inverse.

### Trois unités

- **l/100 km** : litres consommés pour parcourir 100 km.
- **km/l** : kilomètres parcourus avec un litre.
- **mpg** (miles per gallon) : miles parcourus avec un gallon américain.

Le convertisseur accepte n'importe laquelle des trois en entrée et donne n'importe laquelle des trois en sortie.

### Les facteurs exacts

Tout repose sur deux définitions. Un mile vaut environ 1,61 km (la valeur exacte est définie par le NIST), et un gallon américain correspond à 231 pouces cubes, soit environ 3,79 litres. De là découlent les formules :

- km/l = 100 divisé par les l/100 km ;
- mpg = km/l multiplié par le nombre de litres du gallon puis divisé par le nombre de kilomètres du mile ;
- l/100 km = environ 235,21 divisé par les mpg.

Cette dernière constante, l'une des plus utiles à retenir, relie directement les deux grandes conventions.

### Exemples

Une voiture qui consomme **8 l/100 km** parcourt 12,5 km avec un litre, ce qui fait 29,4 mpg. À **4 l/100 km**, on arrive à 58,8 mpg. Dans l'autre sens, **30 mpg** correspondent à 7,84 l/100 km, et **50 mpg** à 4,7 l/100 km.

Un point de repère : 1 mpg équivaut à 0,43 km/l. La conversion de 12,5 km/l vers les l/100 km redonne bien 8, et celle de 8 l/100 km vers lui-même renvoie 8 sans changement.

### Limites

- Le mpg utilisé est le **mpg américain** ; le gallon impérial n'est pas géré ici.
- La consommation que vous constaterez au quotidien peut s'écarter de celle d'une fiche technique.
- Les résultats sont arrondis à deux décimales.

Les facteurs proviennent de la publication spéciale 811 du NIST sur les unités SI, qui donne le mile en kilomètres et la conversion des mpg vers les litres aux 100 km.
