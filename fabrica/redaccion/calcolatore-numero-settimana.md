---
tema: calc-semana-del-anio-it
titulo: Numero di settimana ISO: quando il 1 gennaio sta nell'anno prima
h1: Calcolatore numero di settimana ISO 8601 di una data
titulo_seo: Calcolatore numero di settimana ISO 8601 di una data
descripcion: Scrivi una data e ottieni il numero di settimana ISO 8601 e l'anno ISO; oppure indica anno e settimana per conoscere il lunedì e la domenica di quel periodo.
entradilla: Piani di produzione, scadenze e turni si scandiscono spesso per settimane. Qui trovi il numero corretto secondo lo standard internazionale, anche a cavallo tra due anni.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Se guardi il calendario appeso al muro e il gestionale dell'ufficio, può sembrare che si contraddicano sul numero della settimana. Dipende da quale convenzione usano. Questo calcolatore applica lo standard ISO 8601, il più diffuso nei contesti aziendali europei, e ti dice senza ambiguità in quale settimana cade una data.

### Le regole dello standard

- La settimana va da **lunedì a domenica** e dura 7 giorni.
- La settimana 1 è quella che contiene il **primo giovedì** dell'anno. Equivale a dire che contiene il 4 gennaio.
- Ne consegue che i primi giorni di gennaio possono appartenere all'ultima settimana dell'anno precedente, e gli ultimi giorni di dicembre alla settimana 1 dell'anno dopo.
- Un anno ISO ha 52 oppure 53 settimane.

Il calcolo è semplice: dalla data si risale al giovedì della stessa settimana, si prende l'anno di quel giovedì (l'anno ISO), e si conta a quale settimana corrisponde nel suo anno.

### Due modalità

Nella modalità **data** inserisci un giorno e ottieni il numero di settimana, l'anno ISO, il giorno della settimana (da 1 per il lunedì a 7 per la domenica) e quante settimane ha quell'anno. Nella modalità **settimana** indichi anno e numero, e ricevi le date di inizio e fine.

### Esempi che sorprendono

Il 1 gennaio 2021 era un venerdì e ricade nella settimana 53 dell'anno ISO 2020. Il 3 gennaio 2027 è una domenica ed è ancora la settimana 53 del 2026, un anno che ne conta 53. Al contrario, il 1 gennaio 2026 è un giovedì, quindi è già la settimana 1.

Succede anche a fine anno: il 2024 si chiude con la settimana 52, e gli ultimi giorni di dicembre di quell'anno rientrano nella settimana 1 del 2025.

### Limiti

- Il numero ISO non coincide con quello di molti calendari scolastici, di alcuni software americani o dei calendari che fanno partire la settimana dalla domenica.
- Richiede una data valida; giorni inesistenti vengono rifiutati.
- Non calcola festività, giorni lavorativi o scadenze fiscali.

La definizione proviene dalla ISO 8601, riprodotta nella pubblicazione FIPS 4-1 del NIST del 1991: la prima settimana dell'anno è quella che include il primo giovedì.
