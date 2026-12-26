---
tema: calc-configuracion-electronica-fr
titulo: Ranger les électrons d’un atome, couche après couche
h1: Configuration électronique d’un élément selon son numéro atomique
titulo_seo: Configuration électronique d’un atome : calculateur en ligne
descripcion: Saisissez le numéro atomique Z, de 1 à 108, et lisez la configuration électronique à l’état fondamental, la répartition par couche et les exceptions.
entradilla: Un seul nombre suffit : Z. L’outil affiche l’écriture complète ou abrégée de la configuration et signale quand elle s’écarte de la règle de remplissage.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Au lycée, on apprend à répartir les électrons d’un atome neutre dans les sous-couches 1s, 2s, 2p, 3s, 3p. Le calculateur va plus loin et couvre les éléments dont Z va de 1 à 108, d’après les données du NIST pour l’état fondamental.

### Lire l’écriture

Dans 2p6, le premier chiffre désigne la couche, la lettre la sous-couche et le dernier nombre les électrons qu’elle contient. La somme de ces derniers redonne Z, puisqu’un atome neutre a autant d’électrons que de protons.

La forme abrégée remplace le début par un gaz noble entre crochets. Le résultat principal, lui, indique le nombre d’électrons de la couche occupée la plus externe.

### Exemple : le fer, Z = 26

La configuration complète est 1s2 2s2 2p6 3s2 3p6 3d6 4s2, soit [Ar] 3d6 4s2 en abrégé. Par couche, on compte 2, 8, 14 et 2 électrons. La couche externe en porte donc 2. Aucune exception n’est signalée ici.

Pour un cas plus court, le néon (Z = 10) s’écrit 1s2 2s2 2p6, avec 8 électrons sur sa deuxième couche.

### Quand la règle ne suffit pas

La règle de remplissage donne un ordre commode, mais certains éléments ne la suivent pas :

- pour Z = 24, on attendrait [Ar] 3d4 4s2, or le tableau donne [Ar] 3d5 4s1 ;
- pour Z = 46, la forme réelle est [Kr] 4d10, avec seulement 4 couches occupées et 18 électrons sur la dernière ;
- pour Z = 57, on trouve [Xe] 5d1 6s2 au lieu de [Xe] 4f1 6s2.

L’outil marque ces situations, ce qui évite de recopier une réponse construite mécaniquement.

### Ce que l’outil ne fait pas

- Il traite l’atome neutre : pour un ion, il faut ajouter ou retirer vous-même les électrons, avec la prudence qu’impose le choix de la sous-couche.
- Il ne décrit pas les états excités, seulement l’état fondamental.
- Il n’affiche pas les cases quantiques ni l’orientation des spins.
- Au-delà de Z = 108, aucune valeur n’est proposée.

### Lien avec le tableau périodique

Les électrons de la couche externe aident à situer un élément dans sa famille. Cette lecture est directe pour les premières lignes ; pour les éléments lourds, où les sous-couches d et f se remplissent, mieux vaut vérifier la colonne dans un tableau plutôt que de la déduire de ce seul nombre. Dans un devoir de seconde, limitez-vous aux sous-couches du programme et justifiez chaque étape du remplissage.
