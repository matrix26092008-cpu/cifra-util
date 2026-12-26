---
tema: calc-conversor-viscosidad-fr
titulo: Viscosité dynamique ou cinématique : ne pas les mélanger
h1: Convertisseur de viscosité : poise, stokes et Pa·s
titulo_seo: Convertisseur de viscosité poise, stokes, Pa·s et mm²/s
descripcion: Convertissez une viscosité dynamique en Pa·s, poise ou centipoise, ou cinématique en m²/s, stokes ou centistokes, y compris les unités livre-pied.
entradilla: Le poise et le stokes se ressemblent par leur histoire, pas par ce qu’ils mesurent. Le convertisseur travaille à l’intérieur de chacune des deux familles.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

### Deux grandeurs séparées

La **viscosité dynamique** s’exprime en pascals-secondes, millipascals-secondes, poises, centipoises ou unités livre-pied. La **viscosité cinématique** se note en m²/s, mm²/s, stokes, centistokes ou ft²/s.

On passe de l’une à l’autre en divisant la viscosité dynamique par la masse volumique du fluide. Comme cette donnée n’est pas demandée ici, l’outil ne convertit jamais des poises en stokes.

### La règle de calcul

**résultat = valeur × facteur de l’unité de départ ÷ facteur de l’unité d’arrivée**

Chaque facteur exprime une unité dans l’unité de référence de sa famille.

### Côté dynamique

- 1 P donne 100,00 mPa·s, soit 0,10 Pa·s.
- 1 cP équivaut à 1,00 mPa·s, c’est-à-dire 0,01 P.
- 1 Pa·s représente 10,00 P ou 1 000,00 cP.

Les unités anglo-saxonnes demandent plus d’attention. La livre par pied et par seconde vaut 1,49 Pa·s. La livre-force seconde par pied carré vaut bien davantage, 47,88 Pa·s, soit 32,17 fois la précédente. Leurs symboles, lb/(ft·s) et lbf·s/ft², se ressemblent : relisez la fiche d’origine avant de choisir.

### Côté cinématique

Un stokes correspond à 100,00 mm²/s et à 100,00 cSt. Le pied carré par seconde est une unité très grande en comparaison : 1 ft²/s donne 92 903,04 cSt, ou 929,03 St.

Ne vous étonnez pas qu’un stokes s’affiche comme 0,00 m²/s : la valeur est petite et l’arrondi à deux décimales la masque. Choisissez mm²/s pour la lire.

### Limites d’emploi

La viscosité d’un liquide ou d’un gaz dépend de sa température. Convertir une valeur ne la déplace pas vers une autre température : conservez avec le résultat les conditions de mesure indiquées par le fournisseur. L’outil ne traite pas les échelles empiriques obtenues par temps d’écoulement, ni les fluides dont la viscosité change avec le cisaillement, pour lesquels un seul nombre ne suffit pas. Une valeur nulle reste 0,00 après conversion.
