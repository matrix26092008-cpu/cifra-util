---
tema: calc-movimiento-circular-uniforme-fr
titulo: Tourner à vitesse constante, c’est quand même accélérer
h1: Mouvement circulaire uniforme : vitesses, période, accélération
titulo_seo: Mouvement circulaire uniforme : calcul des grandeurs
descripcion: À partir du rayon et d’une vitesse, d’une période ou d’une fréquence, obtenez les autres grandeurs de la rotation, l’accélération centripète et la force.
entradilla: Un seul renseignement sur le rythme de rotation, plus le rayon, permet de reconstituer le mouvement. La masse ajoute la force correspondante.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
La norme de la vitesse reste fixe, mais le vecteur vitesse pivote en permanence. Il existe donc une accélération, dirigée vers le centre de la trajectoire.

### Les relations utilisées
La vitesse angulaire vérifie ω = 2π/T = 2π·f. On en déduit la vitesse linéaire v = ω·r et l’accélération a = v²/r = ω²·r. La deuxième loi de Newton donne enfin F = m·a.

### On connaît ω
Avec 2 rad/s sur un rayon de 3 m, le point se déplace à 6,00 m/s, boucle un tour en 3,14 s et subit **12,00 m/s²**.

### On connaît la période
Un tour en 2 s à 1 m du centre correspond à une fréquence de 0,50 Hz, à ω = 3,14 rad/s et à une accélération de 9,87 m/s².

### On connaît la fréquence
À 50 Hz sur 0,1 m, la vitesse linéaire atteint 31,42 m/s et l’accélération 9 869,60 m/s². Les pièces tournantes rapides sont ainsi soumises à des efforts considérables malgré leur petite taille.

### Avec une masse
Une voiture de 1000 kg prenant une courbe de 50 m de rayon à 20 m/s a besoin d’une force radiale de 8 000,00 N. Le frottement des pneus doit la fournir ; le calcul ne dit pas si la chaussée le permet.

### Bornes du modèle
L’outil ne traite que la rotation à allure constante sur un cercle. Lorsqu’un mobile freine ou accélère, une composante tangentielle s’ajoute et n’est pas calculée. Dans une boucle verticale, le poids modifie la réaction du support d’un point à l’autre, alors que seule la résultante centripète est affichée. La force centrifuge ressentie par le passager relève d’un référentiel tournant et n’apparaît pas dans ce bilan. Convertissez les tours par minute en hertz en les divisant par le nombre de secondes d’une minute.

Avant de conclure, repérez la grandeur maintenue fixe : à vitesse linéaire donnée, élargir le cercle adoucit le virage, tandis qu’à vitesse angulaire donnée, cela le rend plus brutal.
