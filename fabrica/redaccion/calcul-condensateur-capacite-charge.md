---
tema: calc-condensateur-fr
titulo: Capacité, charge et tension : les relations à connaître
h1: Calcul d'un condensateur : capacité, charge, tension et énergie
titulo_seo: Calcul condensateur : capacité, charge et énergie stockée
descripcion: Calculez la charge, la tension ou la capacité d'un condensateur et l'énergie stockée, avec conversions d'unités, exemples résolus et limites du modèle idéal.
entradilla: Indiquez deux des trois grandeurs parmi la capacité, la tension et la charge : le calculateur retrouve la troisième et l'énergie emmagasinée.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Un condensateur sépare des charges sur deux armatures. Sa capacité C indique quelle charge Q il porte pour chaque volt appliqué : C = Q/V. Ce rapport dépend du composant, pas de la tension du moment.

### Trois façons d'utiliser la formule

- Vous connaissez C et V : la charge vaut Q = C × V.
- Vous connaissez Q et V : la capacité vaut Q/V.
- Vous connaissez Q et C : la tension est Q/C.

L'énergie stockée suit ensuite de E = ½·Q·V.

### Exemple détaillé

Un composant de 100 µF est soumis à 12 V. Il porte alors **1 200 µC** et garde en réserve 7,20 mJ. Le facteur ½ s'explique simplement : pendant la charge, la tension monte progressivement depuis zéro, si bien que les charges ne traversent pas toutes la différence de potentiel finale.

### Attention aux préfixes

La plupart des erreurs viennent des unités. Une capacité de 470 nF sous 5 V correspond à 0,47 µF et à une charge de 2,35 µC ; l'énergie, environ 0,01 mJ, est minuscule. À l'opposé, 1 mF sous 400 V représente 400 000,00 µC et 80 000,00 mJ, des valeurs d'un tout autre ordre de grandeur.

Dans l'autre sens, 660 µC sur 220 µF donnent 3,00 V et 0,99 mJ. Et 4,7 mC sous 10 V révèlent une capacité de 470,00 µF.

### Associer plusieurs condensateurs

En parallèle, les capacités s'ajoutent : C = C1 + C2 + … et chaque branche voit la même tension. En série, ce sont les inverses qui s'additionnent, 1/C = 1/C1 + 1/C2 + …, et la capacité équivalente est plus petite que la plus faible de l'ensemble. C'est le comportement inverse de celui des résistances, un bon moyen de ne pas les confondre.

### Ce que le modèle laisse de côté

Le calcul suppose un condensateur idéal. Un composant réel présente une tolérance sur sa valeur, un courant de fuite et une résistance série ; il se décharge donc lentement même isolé. La tension maximale inscrite sur le boîtier doit toujours être respectée, et les modèles polarisés ne supportent pas d'être branchés à l'envers. Le calculateur ne dit rien non plus sur la durée de charge : elle dépend de la résistance du circuit, qui ne figure pas parmi les données demandées ici.
