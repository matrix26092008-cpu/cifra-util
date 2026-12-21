---
tema: calc-semana-del-anio-fr
titulo: Numéro de semaine ISO : quand la semaine 1 commence l'année précédente
h1: Calculateur de numéro de semaine ISO 8601 pour une date
titulo_seo: Calculateur de numéro de semaine ISO 8601 d'une date
descripcion: Entrez une date pour obtenir son numéro de semaine ISO 8601 et son année ISO, ou un couple année et semaine pour retrouver le lundi et le dimanche concernés.
entradilla: Planning, paie ou production : tout le monde parle de la semaine 3 ou de la semaine 9, mais pas toujours de la même. Ici, la règle est celle de la norme ISO.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Votre agenda papier affiche un numéro de semaine, votre logiciel de gestion en affiche un autre, et le calendrier du collègue venu d'outre-Atlantique un troisième. Les écarts viennent de la convention retenue. Ce calculateur applique la norme ISO 8601, très courante dans les entreprises européennes, pour vous donner une réponse sans ambiguïté.

### Ce que dit la norme

- Une semaine s'étend du **lundi au dimanche** et compte 7 jours.
- La semaine 1 est celle qui contient le **premier jeudi** de l'année, ce qui revient à dire qu'elle contient le 4 janvier.
- Les tout premiers jours de janvier peuvent donc appartenir à la dernière semaine de l'année précédente, et les derniers jours de décembre à la semaine 1 de l'année suivante.
- Une année ISO compte 52 ou 53 semaines.

La méthode tient en trois temps : on repère le jeudi de la semaine de votre date, on retient l'année de ce jeudi (l'année ISO), puis on compte combien de semaines se sont écoulées depuis le début de cette année.

### Deux façons de l'utiliser

En mode **date**, vous saisissez un jour et recevez le numéro de semaine, l'année ISO, le jour de la semaine (1 pour le lundi, 7 pour le dimanche) et le nombre de semaines de cette année. En mode **semaine**, vous indiquez une année et un numéro, et l'outil renvoie les dates de début et de fin.

### Des cas qui surprennent

Le 1er janvier 2021 tombait un vendredi : il appartient à la semaine 53 de l'année ISO 2020. Le 3 janvier 2027 est un dimanche et se trouve encore en semaine 53 de 2026, une année qui en compte 53. À l'inverse, le 1er janvier 2026 est un jeudi, donc déjà en semaine 1.

L'année 2024 s'achève avec la semaine 52, et les derniers jours de décembre 2024 relèvent de la semaine 1 de 2025. Pour l'année 2025, la semaine 1 existe bel et bien, et l'année totalise 52 semaines.

### Limites

- Le numéro ISO ne correspond pas à celui de certains calendriers scolaires ou de logiciels américains qui font commencer la semaine le dimanche.
- Une date invalide est refusée.
- L'outil ne gère ni jours fériés, ni jours ouvrés, ni échéances.

La définition vient de la norme ISO 8601, reproduite dans la publication FIPS 4-1 du NIST en 1991 : la première semaine de l'année est celle qui inclut le premier jeudi.
