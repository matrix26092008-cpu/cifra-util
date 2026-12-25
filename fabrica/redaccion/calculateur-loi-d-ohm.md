---
tema: calc-ley-ohm-fr
titulo: Tension, courant, résistance et puissance : deux suffisent
h1: Loi d'Ohm : calculer tension, intensité, résistance et puissance
titulo_seo: Loi d'Ohm : calculateur U, I, R et puissance électrique
descripcion: Saisissez deux grandeurs parmi la tension, l'intensité, la résistance et la puissance : le calculateur applique la loi d'Ohm et donne les deux autres.
entradilla: À partir de deux valeurs connues, retrouvez les deux autres grandeurs d'un dipôle résistif.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### Les deux égalités de départ

La loi d'Ohm relie la tension aux bornes d'une résistance au courant qui la traverse : **U = R × I** (notée aussi V = I·R). La puissance électrique s'obtient par **P = U × I**. En combinant les deux, on écrit P = R × I² ou P = U² / R, ce qui permet de partir de n'importe quel couple.

Les unités sont le volt, l'ampère, l'ohm et le watt.

### Choisir le bon point de départ

- **U et I** : 12 V et 2 A donnent 6,00 Ω et 24,00 W.
- **U et R** : sous 230 V, une résistance de 46 Ω laisse passer 5,00 A, pour 1 150,00 W.
- **I et R** : 0,5 A dans 100 Ω impose 50,00 V et 25,00 W.
- **U et P** : un appareil de 2 300 W alimenté en 230 V appelle 10,00 A ; sa résistance équivalente est de 23,00 Ω.
- **I et P** : 4 A pour 48 W correspondent à 12,00 V et 3,00 Ω.
- **R et P** : 50 W dans 8 Ω exigent 20,00 V et 2,50 A.

### Attention aux préfixes

Les schémas donnent souvent les courants en milliampères et les résistances en kilo-ohms. Convertissez-les avant la saisie : 1 mA vaut un millième d'ampère. Ainsi, 1,5 V pour un courant d'un seul milliampère conduit à 1 500,00 Ω, et la puissance, trop faible pour apparaître avec deux décimales, s'affiche à 0,00 W.

### Domaine de validité

La relation linéaire vaut pour un conducteur ohmique. Une diode, une DEL ou un moteur ne la suivent pas. Le filament d'une lampe non plus : sa résistance augmente en chauffant, de sorte qu'une mesure à froid ne prédit pas le courant en fonctionnement.

En courant alternatif avec bobines ou condensateurs, il faut tenir compte de l'impédance et du facteur de puissance ; ce calculateur les ignore. Il ne dimensionne pas davantage un câble ou un disjoncteur : pour une installation réelle, les règles de sécurité et l'avis d'un électricien priment sur un résultat théorique.
