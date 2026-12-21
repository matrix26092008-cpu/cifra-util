---
tema: calc-fecha-mas-meses-fr
titulo: Ajouter ou retirer des mois et des semaines à une date
h1: Calculateur pour ajouter des mois et des semaines à une date
titulo_seo: Ajouter des mois et des semaines à une date : calcul
descripcion: Obtenez la date atteinte en ajoutant ou en retirant des mois, des semaines et des jours, avec la règle de date à date et le cas du dernier jour du mois.
entradilla: Choisissez d'ajouter ou de retirer, saisissez la date de départ puis les mois, semaines et jours. Vous obtenez la date finale et l'écart en jours.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Un délai de quatre mois ne compte pas le même nombre de jours selon la période de l'année où il commence. Ce calculateur procède donc comme on le fait pour un délai de procédure : il avance de mois en mois, puis ajoute les semaines et les jours.

### Le principe

Les mois sont appliqués en premier. Le quantième du jour de départ est conservé dans le mois d'arrivée. Lorsque ce quantième n'existe pas, par exemple un 31 dans un mois plus court, la date retenue est le dernier jour de ce mois, et le résultat est signalé comme ajusté. Ensuite viennent les semaines, comptées chacune pour 7 jours, puis les jours isolés. L'outil affiche enfin le nombre de jours écartant le départ et l'arrivée, ainsi que le jour de la semaine de chaque date.

Cette méthode suit l'esprit de la page Justice.fr consacrée au calcul d'un délai en procédure civile : le délai se compte, si possible, de date à date, et un délai exprimé en mois puis en jours se décompte en mois avant d'ajouter les jours. L'exemple qu'elle donne, 4 mois à partir du 31 juillet 2026, s'achève le 30 novembre 2026, dernier jour du mois, et c'est aussi ce que retourne l'outil, 122 jours plus tard.

### Autres cas vérifiés

- Trois mois après une date de la mi-janvier 2026 : même quantième en avril, à 90 jours, sans ajustement.
- Un mois après le 31 janvier 2026 : le 28 février, à 28 jours, avec ajustement. En 2024, année bissextile, on arrive au 29 février, à 29 jours.
- Un mois avant le 31 mars 2026 : le 28 février, 31 jours plus tôt.
- Deux mois après le 31 décembre 2026 : le 28 février 2027, 59 jours plus tard.
- Cumul de 2 mois, 3 semaines et 2 jours depuis la mi-janvier 2026 : on passe d'abord à la mi-mars, puis au début d'avril, soit 82 jours en tout.

### À garder en tête

- L'ajustement de fin de mois ne se défait pas : le 29 février 2024 plus 12 mois donne le 28 février 2025, et retirer 12 mois ne ramène pas au 29.
- Si tous les champs sont à 0, la date reste inchangée.
- Le calcul porte sur des dates du calendrier : jours fériés, week-ends et heures ne sont pas pris en compte.
- Pour un délai juridique ou contractuel, vérifiez le texte qui s'applique à votre situation ; l'outil ne remplace pas l'avis d'un professionnel.
