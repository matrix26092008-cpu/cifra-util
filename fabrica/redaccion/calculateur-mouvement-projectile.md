---
tema: calc-tiro-parabolico-fr
titulo: Équations horaires d’un tir dans le champ de pesanteur
h1: Mouvement d’un projectile : portée, hauteur maximale et durée
titulo_seo: Mouvement d’un projectile : portée et durée du vol
descripcion: Calculez la portée, la hauteur maximale et la durée de vol d’un projectile lancé avec un angle et une altitude initiale, en négligeant le frottement de l’air.
entradilla: Dans un champ de pesanteur uniforme, seul le poids agit. L’horizontale et la verticale se traitent alors séparément, avec le même temps.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
La deuxième loi de Newton donne une accélération égale à **g**, dirigée vers le bas. Il n’y a donc aucune accélération selon l’axe horizontal, et une accélération constante selon l’axe vertical.

### Équations horaires et trajectoire

En notant v0 la vitesse initiale, θ l’angle de tir et h l’altitude de départ :

- x(t) = v0·cos θ·t
- y(t) = h + v0·sin θ·t − ½·g·t²

En isolant t dans la première expression puis en le reportant dans la seconde, on obtient y en fonction de x : c’est l’équation d’une parabole. Le projectile touche le sol lorsque y s’annule, ce qui fixe la durée du vol puis la portée.

### Application : un tir depuis une hauteur

Choisissons v0 = 25 m/s, θ = 36,87°, h = 50 m et g = 10 m/s².

La durée obtenue est de 5 secondes et la portée de 100 mètres, ce qui correspond à une vitesse horizontale constante de 20 m/s. Le sommet culmine à 61,25 mètres, donc un peu plus de 11 mètres au-dessus du point de départ. À l’arrivée, la vitesse vaut 40,31 m/s, nettement plus qu’au lancement : la chute supplémentaire sous le niveau initial a accéléré l’objet.

### Lire les cas extrêmes

Un tir horizontal à 20 m/s depuis 20 mètres atteint le sol en 2 secondes, à 40 mètres du pied. Un tir vertical à la même vitesse monte à 20 mètres et redescend au même endroit après 4 secondes. Sans vitesse initiale, on retrouve la chute libre : depuis 5 mètres, elle dure 1 seconde et s’achève à 10 m/s.

À partir du sol et avec 30° d’inclinaison, un lancement à 20 m/s porte à 34,64 mètres après 2 secondes en l’air.

### Domaine de validité

Les frottements sont négligés, tout comme la poussée d’Archimède et la rotation de l’objet. L’hypothèse convient à une bille dense sur quelques mètres, beaucoup moins à un volant de badminton. Le sol est supposé plat et horizontal, à l’altitude zéro. La valeur de g est réglable : 9,81 m/s² au voisinage de la Terre, ou 10 pour les calculs de tête comme ci-dessus. Vérifiez enfin que la calculatrice que vous utilisez à côté est bien en degrés.
