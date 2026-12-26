---
tema: calc-campo-magnetico-hilo-solenoide-fr
titulo: Fil, spire ou solénoïde : quelle expression pour B ?
h1: Champ magnétique d'un fil, d'une spire ou d'un solénoïde
titulo_seo: Champ magnétique : fil, spire et solénoïde, le calculateur
descripcion: Calculez le champ magnétique d'un fil rectiligne, au centre d'une spire ou dans un solénoïde : formules, unités à saisir, exemples chiffrés et hypothèses.
entradilla: Choisissez la géométrie, indiquez l'intensité et les longueurs en centimètres, et obtenez la norme du champ en microteslas.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Un courant crée un champ magnétique dont la valeur dépend de la forme du circuit. Trois configurations reviennent sans cesse en physique, notamment en classe préparatoire, parce que leurs symétries permettent d'obtenir une expression simple.

### Le fil rectiligne infini

À la distance d du fil, B = μ0·I/(2π·d). Les lignes de champ sont des cercles centrés sur le conducteur, et le champ décroît comme l'inverse de la distance. Avec 20 A à 2 cm, on lit **200,00 µT**. Avec 5 A à 10 cm, seulement 10,00 µT.

### La spire, en son centre

Ici B = μ0·N·I/(2R), pour N tours de rayon R. Le champ est porté par l'axe de la spire. Une spire unique de 10 cm de rayon parcourue par 5 A donne 31,42 µT. Une bobine plate de 50 tours, de rayon 5 cm, sous 2 A, atteint 1 256,64 µT.

### Le solénoïde

À l'intérieur, B = μ0·μr·N·I/L. Seul le nombre de spires par mètre compte, avec l'intensité et le noyau.

| Spires | Longueur | Intensité | μr | Champ |
|---|---|---|---|---|
| 500 | 25 cm | 2 A | 1 | 5 026,55 µT |
| 1000 | 50 cm | 1 A | 1 | 2 513,27 µT |
| 100 | 20 cm | 0,5 A | 200 | 62 831,85 µT |

Les deux premières lignes ont la même densité, 2 000 spires par mètre : diviser le courant par deux divise le champ par deux. La troisième montre le poids du noyau, qui porte le résultat à 62,83 mT.

### Saisie et résultat

Entrez l'intensité en ampères et les dimensions en centimètres ; la conversion en mètres est faite pour vous. Le nombre de spires doit être entier et toutes les grandeurs strictement positives. Sans noyau, laissez μr à 1.

### Hypothèses à garder en tête

- Le fil est supposé très long devant d ; un segment court se traite autrement.
- La formule de la spire ne vaut qu'au centre, pas ailleurs dans son plan.
- Le solénoïde est idéal, long devant son diamètre : près des extrémités, le champ réel s'affaiblit.
- La perméabilité d'un matériau ferromagnétique n'est pas réellement constante, et la saturation est ignorée.
- Seule la norme est calculée. Le sens se détermine avec la règle de la main droite, et la superposition de plusieurs sources reste à faire vectoriellement.
