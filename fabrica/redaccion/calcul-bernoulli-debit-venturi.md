---
tema: calc-continuidad-bernoulli-fr
titulo: Effet Venturi : du débit volumique à la pression au col
h1: Calcul de débit et de pression avec Bernoulli et Venturi
titulo_seo: Calcul Bernoulli : débit, vitesse et pression (Venturi)
descripcion: Déterminez le débit, la vitesse et la pression d’un fluide parfait dans une conduite qui se resserre ou change d’altitude, avec un exemple entièrement résolu.
entradilla: Indiquez les deux diamètres, la vitesse et la pression d’entrée, la masse volumique et la dénivelée : vous obtenez l’état du fluide en sortie.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Un rétrécissement dans une conduite accélère le liquide et fait baisser sa pression. Cet effet Venturi découle de deux relations du programme de terminale : la conservation du débit volumique et la relation de Bernoulli.

### Les relations utilisées

La première s’écrit Q = v1·A1 = v2·A2, où A désigne l’aire de la section. La seconde relie les deux points d’un écoulement permanent :

p1 + ρ·v1²/2 = p2 + ρ·v2²/2 + ρ·g·(z2 − z1)

Pour une section circulaire, l’aire dépend du carré du diamètre. C’est pourquoi un diamètre divisé par 2 multiplie la vitesse par 4.

### Exemple : un col de 5 cm

De l’eau (1 000 kg/m³) circule à 1 m/s dans un tuyau horizontal de 10 cm, sous 150 kPa. Le tube se resserre à 5 cm.

- débit volumique : 7,85 L/s ;
- vitesse au col : 4 m/s ;
- pression au col : **142,50 kPa** ;
- variation de pression : −7,50 kPa.

### Remonter de la pression au débit

Sur un tube de Venturi, on mesure souvent l’écart de pression pour en déduire le débit. Le calculateur procède dans l’autre sens : il part de la vitesse d’entrée. Vous pouvez toutefois ajuster v1 jusqu’à retrouver l’écart relevé, en gardant à l’esprit qu’il augmente avec le carré de la vitesse.

### Et dans un élargissement ?

L’inverse se produit. En passant de 2 cm à 4 cm avec une vitesse initiale de 8 m/s et une pression de 100 kPa, l’eau ralentit à 2 m/s et la pression monte à 130 kPa. Le débit vaut alors 2,51 L/s.

### Saisie et limites

Les diamètres sont en centimètres, les pressions en kilopascals et la dénivelée z2 − z1 en mètres, négative si la sortie est plus basse.

Le modèle suppose un fluide parfait et incompressible. Il néglige la viscosité, les frottements sur les parois, les pertes dans les coudes et toute pompe entre les deux sections. Un débitmètre réel demande donc un étalonnage, et la pression mesurée s’écarte de la valeur théorique. Si le résultat en pression absolue devient négatif, les données saisies ne correspondent à aucun écoulement liquide possible.
