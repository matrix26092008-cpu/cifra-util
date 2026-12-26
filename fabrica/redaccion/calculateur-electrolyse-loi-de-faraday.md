---
tema: calc-electrolisis-faraday-fr
titulo: De l’intensité du courant à la masse déposée
h1: Calcul de la masse formée par électrolyse (loi de Faraday)
titulo_seo: Électrolyse : calculer la masse avec la loi de Faraday
descripcion: Calculez la masse produite à une électrode à partir de l’intensité, de la durée, de la masse molaire et du nombre d’électrons échangés par entité.
entradilla: Quatre données suffisent pour estimer la masse d’espèce formée pendant une électrolyse menée à intensité constante.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Lors d’une électrolyse, le générateur impose une transformation : la quantité de matière obtenue est proportionnelle à la charge électrique qui traverse la cellule. Le programme de terminale demande justement de relier durée, intensité et quantités de produits.

### La chaîne de calcul

1. La charge : Q = I × t, en coulombs, avec la durée convertie en secondes.
2. La quantité d’électrons : Q divisée par la constante de Faraday, F = 96 485,33 C/mol.
3. La quantité de produit : celle des électrons divisée par z, le nombre d’électrons de la demi-équation.
4. La masse : cette quantité multipliée par la masse molaire M.

En une seule ligne : **m = M·I·t / (z·F)**.

### Exemple pas à pas

Soit une espèce de masse molaire 27 g/mol, avec z = 3, sous 10 A pendant 60 minutes. La charge vaut 36 000 C. Cela représente environ 0,37 mol d’électrons, donc 0,12 mol de produit, puisqu’il en faut trois pour chaque entité. La masse calculée est de **3,36 g**.

### Sensibilité aux paramètres

Avec M = 100 g/mol, z = 1, une intensité de 5 A et 193 minutes, on atteint 60,01 g. À l’opposé, une espèce de masse molaire 2 g/mol, avec z = 2 et 1 A pendant 96,5 minutes, ne donne que 0,06 g pour 5 790 C.

À charge égale, la masse croît avec M et diminue quand z augmente. Doubler l’intensité ou la durée double le résultat.

### Précautions de saisie

La durée se saisit en minutes dans le formulaire, alors que la formule travaille en secondes : la conversion est faite pour vous, ne la faites pas une seconde fois. La valeur de z se lit sur la demi-équation de l’électrode étudiée, pas sur l’équation globale.

Pour un courant très faible et une durée brève, l’affichage à deux décimales peut indiquer 0,00 g alors que la charge, ici de 0,06 C par exemple, n’est pas nulle.

### Limites du modèle

Le résultat est une masse théorique. Il suppose que tout le courant sert à la réaction envisagée et que l’intensité reste constante. En pratique, une réaction concurrente, comme le dégagement d’un gaz issu du solvant, ou des pertes de dépôt conduisent à une masse mesurée inférieure. Pour un produit gazeux, la calculatrice donne aussi une masse ; la conversion en volume reste à faire à part, avec le volume molaire adapté à vos conditions.
