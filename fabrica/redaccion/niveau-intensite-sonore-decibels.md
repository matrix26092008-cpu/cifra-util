---
tema: calc-nivel-sonoro-fr
titulo: Passer des watts par mètre carré aux décibels
h1: Niveau d’intensité sonore en décibels : calculateur
titulo_seo: Niveau d’intensité sonore en décibels : calcul L et I
descripcion: Calculez le niveau sonore L en dB à partir de l’intensité I, ou retrouvez I depuis les décibels, avec la formule du lycée et des exemples corrigés.
entradilla: Saisissez une intensité pour obtenir un niveau en décibels, ou faites le chemin inverse.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

L’oreille perçoit des sons dont les intensités s’étendent sur une plage immense. Plutôt que de manipuler des puissances de dix, on utilise une échelle logarithmique : le décibel. Le programme de spécialité physique-chimie de terminale demande de savoir exploiter cette expression.

### La relation à connaître

**L = 10 · log₁₀(I / I₀)**

I est l’intensité sonore en W/m², et I₀ la référence, égale à 10⁻¹² W/m². Dans l’autre sens, on isole l’intensité : I = I₀ · 10^(L/10).

### Exemple résolu

Prenons I = 1 × 10⁻⁵ W/m². On divise par I₀, on prend le logarithme décimal, puis on multiplie par 10 : le niveau obtenu est de 70,00 dB.

Deux repères encadrent l’échelle : une intensité égale à la référence donne 0,00 dB, tandis que 1 W/m² correspond à 120,00 dB.

### Ce que le logarithme change

Les niveaux ne s’additionnent pas comme des longueurs. Avec 2 × 10⁻⁶ W/m², on lit 63,01 dB. Si une seconde source identique fonctionne en même temps, l’intensité double et le niveau passe seulement à 66,02 dB, et non au double.

À l’inverse, multiplier l’intensité par 10 ajoute 10 dB : c’est ainsi que l’on va de 70,00 dB à 80,00 dB.

### Retrouver l’intensité

Pour 130 dB, le calculateur affiche 10,00 W/m². Pour des niveaux faibles, l’intensité est si petite que l’affichage à deux décimales indique 0,00 ; c’est le cas à 50 dB, alors que l’intensité n’est pas nulle. Écrivez-la alors vous-même avec la relation inverse et une puissance de dix.

### Limites du calcul

Le résultat concerne un niveau physique, sans la pondération que les sonomètres appliquent pour imiter la sensibilité de l’oreille. La fréquence du son n’intervient pas. La formule ne dit rien non plus de l’atténuation avec la distance, des réflexions sur les murs ou de la durée d’exposition. Pour évaluer un risque auditif au travail ou chez soi, une mesure avec un appareil adapté reste nécessaire.
