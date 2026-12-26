---
tema: calc-particulas-atomo-fr
titulo: Composer un atome ou un ion à partir de Z, A et la charge
h1: Protons, neutrons et électrons d’un isotope ou d’un ion
titulo_seo: Protons, neutrons, électrons : calculateur d’atome et d’ion
descripcion: Indiquez le numéro atomique, le nombre de masse et la charge : le calculateur donne les protons, les neutrons et les électrons d’un atome ou d’un ion.
entradilla: Trois informations tirées de l’écriture d’un noyau et de la charge permettent de retrouver toutes les particules.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

L’écriture conventionnelle d’un noyau fournit deux nombres : **Z**, le numéro atomique, placé en bas, et **A**, le nombre de nucléons, placé en haut. Pour un ion, on ajoute la charge, positive ou négative.

### Trois soustractions, ou presque

- Le nombre de protons est égal à Z.
- Le nombre de neutrons vaut A − Z.
- Le nombre d’électrons vaut Z − charge.

Le signe de la charge compte. Un cation a perdu des électrons, un anion en a gagné. Soustraire une charge négative revient à additionner.

### L’ion chlorure

Prenons Z = 17, A = 35 et une charge de −1. Le noyau du chlore contient 17 protons et 35 − 17 = 18 neutrons. Le nombre d’électrons est 17 − (−1) = 18. Le résultat mis en avant par l’outil est le nombre de neutrons.

### Quelques autres cas

| Espèce | Protons | Neutrons | Électrons |
|---|---|---|---|
| Na, A = 23, charge +1 | 11 | 12 | 10 |
| C, A = 14, neutre | 6 | 8 | 6 |
| Fe, A = 56, charge +3 | 26 | 30 | 23 |
| O, A = 16, charge −2 | 8 | 8 | 10 |

L’ion H, avec A = 1 et une charge +1, est un cas parlant : 1 proton, 0 neutron et 0 électron. Il ne reste que le noyau. À l’autre extrémité, un atome neutre d’uranium avec A = 238 réunit 92 électrons et 146 neutrons.

### Dans l’autre sens

Le programme de seconde demande aussi d’écrire le symbole d’un noyau à partir de sa composition. Le raisonnement s’inverse sans difficulté : Z est le nombre de protons, et A la somme des protons et des neutrons. L’élément se lit grâce à Z, jamais grâce à A.

### Précautions

L’outil calcule à partir de ce que vous saisissez. Il ne dit pas si l’isotope demandé existe réellement ni s’il est stable, et une charge peu vraisemblable sera traitée comme les autres. Il faut aussi que A soit au moins égal à Z, sinon le nombre de neutrons serait négatif et n’aurait aucun sens.

Le nombre de masse d’un isotope est un entier : ne le confondez pas avec la masse molaire indiquée dans le tableau périodique, qui peut comporter des décimales. Pour réviser, essayez de prévoir les trois nombres avant de lancer le calcul, puis comparez.
