---
tema: calc-champ-potentiel-electrique-fr
titulo: Champ et potentiel d’une charge : bien distinguer les deux
h1: Calculateur de champ et de potentiel électrique
titulo_seo: Calculateur de champ électrique et de potentiel en ligne
descripcion: Calculez le champ et le potentiel créés par une charge ponctuelle, ou le champ uniforme entre deux armatures, avec formules, exemples chiffrés et limites.
entradilla: Le champ est un vecteur dont vous obtenez ici la norme ; le potentiel est un nombre qui garde le signe de la charge. Deux modes permettent de les calculer.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

En électrostatique, programme de la classe préparatoire MP, une charge ponctuelle q crée à la distance r :

- un champ de norme **E = k·|q| / r²**, en volts par mètre ;
- un potentiel **V = k·q / r**, en volts.

La constante vaut k = 1/(4π·ε0), où ε0 est la permittivité du vide.

### La charge ponctuelle en pratique

Prenez une charge de −5 µC observée à 2 m. La norme du champ atteint 11 234,44 V/m et le potentiel vaut −22 468,88 V. La valeur absolue fait disparaître le signe dans E, alors qu’il reste dans V. La charge étant négative, le champ pointe vers elle.

Avec 2 nC à 10 cm, vous obtenez 1 797,51 V/m et 179,75 V. En rapprochant le point de mesure, 3 nC à 3 mm donnent 2 995 850,60 V/m pour un potentiel de 8 987,55 V. Le champ réagit plus vivement à la distance que le potentiel, puisqu’elle y figure au carré.

Si la charge est nulle, les deux grandeurs valent 0,00.

### Entre deux armatures

Le second mode traite un champ supposé uniforme : **E = |V| / d**, où d est l’écartement et V la tension appliquée.

Sous 100 V avec des plaques séparées de 1 cm, le champ est de 10 000,00 V/m. Une tension de 6 kV sur 2 mm porte E à 3 000 000,00 V/m. Et −12 V répartis sur 0,5 m donnent 24,00 V/m : le signe de la tension n’agit pas sur la norme.

### Ce que le modèle suppose

La formule en 1/r² concerne une charge réduite à un point, placée dans le vide. Elle n’a pas de sens en r = 0 et ne décrit pas l’intérieur d’un conducteur ni d’un objet étendu. Pour plusieurs charges, il faut additionner les potentiels algébriquement et les champs vectoriellement ; l’outil ne réalise pas cette superposition.

L’expression entre armatures néglige les effets de bord et ne tient pas compte d’un isolant glissé entre les plaques. Vérifiez enfin les unités choisies avant de lire le résultat : confondre nanocoulomb et microcoulomb, ou millimètre et centimètre, change l’ordre de grandeur sans que rien ne paraisse anormal à l’écran.
