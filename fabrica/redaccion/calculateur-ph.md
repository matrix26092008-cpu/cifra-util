---
tema: calc-ph-fr
titulo: Lire l’acidité d’une solution en puissances de dix
h1: Calculer le pH à partir de la concentration en ions oxonium
titulo_seo: Calcul du pH et du pOH à partir de la concentration H3O+
descripcion: Passez de la concentration en ions oxonium au pH et au pOH, ou l’inverse, avec un pKw modifiable, des exemples corrigés et les limites de la relation.
entradilla: Gagner une unité de pH revient à diviser par dix la concentration en ions oxonium. Ce calculateur fait la conversion dans les deux sens.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
La définition retenue est pH = −log([H3O+]/c°), avec une concentration standard c° de 1 mol/L et un logarithme de base 10. Réciproquement, [H3O+] = 10^(−pH) mol/L, et pOH = pKw − pH.

### Partir de la concentration
Une solution à 10⁻³ mol/L a un **pH de 3,00** et un pOH de 11,00. Pour 2 × 10⁻⁵ mol/L, on trouve 4,70 et 9,30. À 0,5 mol/L, le pH tombe à 0,30, pour un pOH de 13,70.

### Partir du pH
Un pH de 2 traduit une concentration de 0,01 mol/L. Un pH nul correspond à 1 mol/L, et un pH de -1 à 10 mol/L, avec un pOH de 15,00. Les bornes 0 et 14 que l’on voit sur les bandelettes ne sont donc pas des limites absolues.

### Changer le pKw
Le produit ionique de l’eau varie avec la température. Vers 25 °C on prend pKw = 14, mais vous pouvez saisir une autre valeur : avec 0,25 mol/L et 13,99, le pH vaut 0,60 et le pOH 13,39. La neutralité correspond à la moitié du pKw, pas forcément à 7.

### Précautions
La formule emploie des concentrations et suppose une solution suffisamment diluée. Pour les milieux concentrés, l’activité des ions s’écarte de la concentration et un pH-mètre peut afficher autre chose.

Il faut aussi connaître [H3O+]. Un acide faible n’est que partiellement dissocié : la concentration apportée n’est pas celle des ions formés, et l’équilibre doit être résolu d’abord. Pour une base, calculez le pOH à partir des ions hydroxyde puis retranchez-le du pKw. Enfin, pour un acide fort extrêmement dilué, les ions issus de l’autoprotolyse de l’eau ne sont plus négligeables, et appliquer directement la formule donnerait une solution basique, ce qui est absurde.

Au laboratoire, confrontez la valeur calculée à une mesure : un écart peut venir d’une dilution imprécise, d’un appareil mal étalonné ou d’une hypothèse de dissociation totale qui ne tient pas.
