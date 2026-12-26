---
tema: calc-ondas-estacionarias-fr
titulo: Cordes et tuyaux : trouver les fréquences propres
h1: Ondes stationnaires : fréquences des modes propres
titulo_seo: Ondes stationnaires : modes propres d’une corde ou tuyau
descripcion: Déterminez la fréquence du mode n d’une corde, d’un tuyau ouvert ou d’un tuyau fermé à une extrémité, avec la longueur d’onde, les nœuds et les ventres.
entradilla: Choisissez le type de résonateur, la longueur, la célérité et le rang : la fréquence et la géométrie de l’onde s’affichent.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Un milieu borné n’accepte pas n’importe quelle vibration. Seules certaines fréquences permettent à l’onde réfléchie de se superposer à l’onde incidente en formant un motif fixe : ce sont les modes propres.

### Deux formules à retenir

- **Corde fixée aux deux bouts, ou tuyau ouvert** : f_n = n·v / (2L), avec n entier.
- **Tuyau fermé à une extrémité** : f_n = n·v / (4L), avec n impair seulement.

L désigne la longueur en mètres et v la célérité en mètres par seconde.

### La corde

Sur 1 m, avec une célérité de 100 m/s, le fondamental est à 50 Hz. Au rang 3, la fréquence monte à **150,00 Hz**, la longueur d’onde vaut 0,67 m et l’on compte 4 nœuds pour 3 ventres. Les nœuds des extrémités sont inclus dans ce total.

Au rang 10 d’une corde de 2 m parcourue à 200 m/s, on arrive à 500 Hz, avec 11 nœuds et 10 ventres.

### Ouvert ou fermé : la différence

Prenons 0,5 m de tube et 340 m/s. Fermé d’un côté, le premier mode se situe à 170 Hz et la longueur d’onde vaut 2 m, soit quatre fois le tuyau. Ouvert des deux côtés et excité au rang 2, il résonne à 680 Hz, avec une longueur d’onde de 0,5 m.

Dans le tuyau fermé, l’extrémité bouchée impose un nœud de vibration et l’extrémité libre un ventre. Cette dissymétrie supprime les rangs pairs. Par exemple, avec L = 0,85 m et n = 3, on trouve 300 Hz pour un fondamental de 100 Hz.

### Ce que suppose le calcul

La célérité est une donnée que vous fournissez : elle dépend de la tension et de la masse linéique pour une corde, ou des conditions de l’air pour un tuyau, et l’outil ne la déduit pas. Le modèle néglige aussi la correction d’extrémité des tuyaux réels, qui allonge un peu la colonne d’air vibrante, ainsi que la raideur d’une corde. Une fréquence mesurée au laboratoire peut donc s’écarter légèrement de la valeur théorique.

Si vous cherchez la longueur à donner à un tube, retournez la relation : L = n·v / (2f) ou n·v / (4f) selon le cas, puis vérifiez avec le formulaire.
