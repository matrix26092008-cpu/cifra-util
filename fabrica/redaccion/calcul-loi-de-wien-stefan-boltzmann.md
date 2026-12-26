---
tema: calc-cuerpo-negro-fr
titulo: Corps noir : couleur dominante et puissance rayonnée
h1: Calcul de la loi de Wien et de la loi de Stefan-Boltzmann
titulo_seo: Loi de Wien et Stefan-Boltzmann : calcul du corps noir
descripcion: À partir d’une température ou d’une longueur d’onde maximale, calculez le pic d’émission d’un corps noir et la puissance rayonnée par sa surface.
entradilla: Partez de la température en kelvins ou de la longueur d’onde du maximum, ajoutez une surface et lisez le rayonnement correspondant.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Tout corps chauffé émet un rayonnement. Pour le modèle idéal du corps noir, la température suffit à dire où se situe le maximum du spectre et combien d’énergie quitte chaque mètre carré.

### Deux lois complémentaires

- **Loi de Wien** : λmax = b/T, avec b proche de 2 897,77 µm·K. Plus l’objet est chaud, plus le pic glisse vers les courtes longueurs d’onde.
- **Loi de Stefan-Boltzmann** : P/A = σT⁴, où σ est la constante de Stefan-Boltzmann. La grandeur obtenue s’appelle l’exitance, en W/m².

En multipliant l’exitance par la surface, on obtient la puissance totale.

### Exemple à 5 800 K

Pour une température de 5 800 K et une surface de 2 m² :

1. longueur d’onde du maximum : 499,62 nm, dans le domaine visible ;
2. exitance : 64 168 769,43 W/m² ;
3. puissance : **128 337 538,87 W**.

À 300 K, le pic se trouve à 9 659,24 nm, dans l’infrarouge, et chaque mètre carré n’émet que 459,30 W.

### Lire la puissance quatrième

La température intervient à la puissance 4 : doubler T multiplie donc le rayonnement par 2⁴. Une erreur modeste sur T se répercute donc fortement sur le résultat. Pensez aussi à convertir les degrés Celsius en kelvins avant la saisie.

### Partir de la longueur d’onde

Le calcul fonctionne aussi à rebours. Un maximum observé à 1 000 nm correspond à 2 897,77 K. Un maximum à 10 000 nm correspond à 289,78 K, avec une exitance de 399,82 W/m².

### Ce que le modèle néglige

Un objet réel n’est pas un corps noir parfait : son émissivité, inférieure à 1, réduit la puissance émise et peut varier avec la longueur d’onde. Le résultat ne retranche pas non plus le rayonnement reçu de l’environnement ; il ne s’agit donc pas d’un bilan thermique net. La conduction et la convection sont absentes. Enfin, la couleur perçue d’un objet éclairé vient surtout de la lumière qu’il réfléchit, et ne permet pas d’appliquer la loi de Wien.
