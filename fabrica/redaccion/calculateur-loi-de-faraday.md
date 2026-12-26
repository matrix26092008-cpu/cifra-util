---
tema: calc-loi-faraday-fr
titulo: Flux qui varie, tension qui apparaît
h1: Calculateur de la loi de Faraday : flux et f.é.m. induite
titulo_seo: Calculateur loi de Faraday : force électromotrice induite
descripcion: Calculez la force électromotrice induite moyenne d’une bobine à partir du champ, de la surface et de l’angle, ou directement de la variation du flux.
entradilla: Une bobine traversée par un flux magnétique changeant devient le siège d’une force électromotrice. L’outil en donne la valeur moyenne sur la durée choisie.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

La relation appliquée est

**ε = −N·(Φ2 − Φ1) / Δt**

avec N le nombre de spires, Φ1 et Φ2 le flux avant et après, et Δt la durée. Pour un champ uniforme à travers une surface plane, **Φ = B·A·cos θ**, où θ est l’angle entre le champ et la normale à la surface.

### À partir du champ magnétique

Une bobine de 100 spires, de section 100 cm², est orientée face au champ (θ = 0). Celui-ci passe de 0 à 0,5 T en 0,1 s. Le produit N·ΔΦ vaut 0,50 Wb et la f.é.m. moyenne est de −5,00 V. Le signe moins traduit la loi de Lenz : le courant induit s’oppose à la cause qui le produit.

Avec 200 spires de 0,05 m² inclinées à 60°, un champ qui chute de 0,8 à 0,2 T en 20 ms produit 150,00 V. La valeur est positive parce que le flux diminue.

À 90°, les lignes de champ rasent la surface : 300 spires ne recueillent aucun flux et l’on obtient 0,00 V.

### Autres façons de saisir

Vous pouvez aussi faire varier la surface sous un champ constant. Pour 50 spires dans 400 mT, une aire réduite de 200 à 50 cm² en 0,5 s donne 0,60 V.

Si vous connaissez déjà les flux, entrez-les directement. Un passage de 3 à 7 mWb en 2 ms sur une seule spire conduit à −2,00 V. Quand Φ1 et Φ2 sont égaux, la tension induite est nulle, quel que soit le nombre de spires.

### Portée du calcul

Le résultat est une **moyenne** entre deux instants. Si le flux varie de manière irrégulière ou sinusoïdale, la valeur instantanée s’obtient par la dérivée −N·dΦ/dt et peut s’écarter nettement de ce nombre.

Le champ est supposé uniforme sur toute la section, et toutes les spires sont censées embrasser le même flux. L’outil ne calcule ni le courant, qui dépend de la résistance du circuit, ni les effets de l’auto-induction. Faites attention aux préfixes : millitesla, milliweber et milliseconde doivent être choisis dans les listes et non convertis deux fois à la main.
