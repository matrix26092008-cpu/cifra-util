---
tema: calc-efecto-fotoelectrico-fr
titulo: Bilan d’énergie d’un photon qui arrache un électron
h1: Effet photoélectrique : calcul de l’énergie cinétique maximale
titulo_seo: Effet photoélectrique : calcul d’énergie et de fréquence
descripcion: Calculez l’énergie cinétique maximale des électrons, le travail d’extraction, la fréquence seuil et la tension d’arrêt à partir d’une longueur d’onde.
entradilla: Donnez la lumière (fréquence ou longueur d’onde) et le métal : vous saurez si des électrons sortent et avec quelle énergie au maximum.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Éclairer un métal ne suffit pas à en extraire des électrons : chaque photon doit apporter, à lui seul, au moins le travail d’extraction W. Le surplus devient de l’énergie cinétique, selon la relation h·f = W + Ec,max.

### Un exemple à 400 nm

Prenons une radiation de longueur d’onde 400 nm sur un métal tel que W = 2,3 eV. Le photon transporte 3,10 eV. Il reste donc **0,80 eV** d’énergie cinétique maximale, et une tension d’arrêt de 0,80 V suffit à stopper les électrons les plus rapides.

Passez à 700 nm avec le même métal : le photon n’a plus que 1,77 eV. Il n’y a pas d’émission, et la calculatrice affiche 0,00.

### Entrer par la fréquence

Avec une lumière de 1000 THz et W = 2 eV, l’énergie maximale est de 2,14 eV et la fréquence seuil vaut 483,60 THz, donnée par f0 = W/h. Vous pouvez aussi partir du seuil : pour f0 = 500 THz, le travail d’extraction est de 2,07 eV, et une radiation à 1200 THz laisse 2,89 eV aux électrons. Pile au seuil, l’électron sort sans vitesse.

### Remonter au métal

Si vous mesurez une tension d’arrêt de 0,5 V sous 250 nm, la calculatrice en déduit un travail d’extraction de 4,46 eV. C’est la démarche d’une séance de travaux pratiques : une mesure électrique renseigne sur le matériau.

### Ce que le modèle ignore

L’énergie annoncée est un maximum. Beaucoup d’électrons sortent avec moins, car ils en perdent avant de quitter la surface. L’intensité de la lumière n’apparaît pas dans le bilan : au-delà du seuil, elle modifie le nombre d’électrons émis, pas leur énergie maximale. Le calcul ne donne ni courant ni rendement.

Surveillez enfin les unités. Le travail d’extraction peut aussi être saisi en joules : une valeur équivalant à 3,99 eV, éclairée sous 200 nm par des photons de 6,20 eV, laisse 2,20 eV. Une longueur d’onde tapée en mètres au lieu de nanomètres change complètement l’ordre de grandeur.
