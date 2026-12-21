---
tema: calc-valor-futuro-aportaciones-it
titulo: Capitale iniziale più versamenti: quanto avrai alla fine del periodo
h1: Calcolatore montante con versamenti periodici e interesse composto
titulo_seo: Calcolatore montante con versamenti periodici e interesse
descripcion: Calcola il montante di un capitale iniziale con versamenti mensili, trimestrali, semestrali o annuali, a inizio o fine periodo, a interesse composto.
entradilla: Imposti capitale di partenza, importo versato, tasso, durata e frequenza: il calcolatore separa quanto hai messo di tasca tua da quanto è maturato in interessi.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Mettere da parte una somma una volta ogni tanto è diverso dal farlo con regolarità, e anche il calcolo cambia. Questo strumento risponde a una domanda pratica: se parto da un capitale e verso ogni mese, trimestre, semestre o anno una cifra fissa, quanto avrò quando il periodo finisce? Il risultato è un montante che somma tre parti: il capitale iniziale, i versamenti e gli interessi composti.

### Cosa inserire

- il **capitale iniziale**, che può essere anche zero;
- il **versamento periodico**;
- il **tasso annuo** in percentuale, anche zero o negativo;
- la **durata in anni**;
- la **frequenza**: annuale, semestrale, trimestrale o mensile;
- il **momento** del versamento, a inizio o a fine periodo.

### La logica del calcolo

Il tasso annuo viene diviso per il numero di periodi in un anno, e gli interessi si capitalizzano con la stessa cadenza dei versamenti. Il capitale iniziale cresce di periodo in periodo, mentre ogni versamento matura per il tempo che gli resta. Se versi all'inizio del periodo anziché alla fine, ogni rata lavora per un periodo in più e il montante sale un poco. Quando il tasso è zero non ci sono interessi: il risultato è il capitale più le rate moltiplicate per il numero dei periodi.

### Esempi

Con partenza da zero, rate da 100 € al mese per 10 anni e tasso 0, ottieni 12.000 €: sono tutti soldi versati da te.

Versando 1.200 € una volta all'anno per 10 anni al 5% e partendo da zero, il montante è 15.093,47 €. Hai versato 12.000 €, quindi gli interessi sono 3.093,47 €.

Più articolato è il caso con **1.000 €** iniziali, **100 €** al mese, tasso **6%** e **5 anni**. Se la rata cade a fine mese, il montante è 8.325,85 € su 7.000 € versati, con 1.325,85 € di interessi. Spostando la rata a inizio mese salgono a 8.360,74 € e 1.360,74 €.

Anche un tasso negativo è ammesso: 2.000 € iniziali, 150 € al mese, meno 2% e 3 anni portano a 7.128,87 €, cioè 271,13 € in meno dei 7.400 € versati.

### Limiti

- Il tasso è fisso per tutta la durata e non tiene conto di tasse, commissioni o inflazione.
- Versamenti e capitalizzazione hanno la stessa frequenza; non si possono combinare cadenze diverse.
- Le rate sono costanti: aumenti, pause e prelievi non sono previsti.
- Il montante è una proiezione, non una promessa di rendimento di un prodotto reale.

La formula è quella della capitalizzazione composta presentata nei quaderni didattici della Banca d'Italia, estesa ai periodi infra annuali e alle rate costanti.
