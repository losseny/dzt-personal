# VND-23 Het dagplan

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de getimede items van vandaag op volgorde met hun soort; alleen bij zakelijke items de titel. Een werkblok van DZT Mail draagt zijn zaak (gesprek, todo of stap); een reisblok zegt wat mee moet. Ook eerder vandaag (de laatste afspraak op locatie) en morgen voor de avond.
- **Stand in v1:** aan (`vandaag/moment.mjs:106-177`).
- **Wie:** de eigenaar, in het antwoord van `GET /api/moment` (`vandaag/moment.mjs:191`).
- **Schermen:** Je dag en het startscherm (de opening van Chief in `jedag.js`; de zinnen van het dagplan maakt [VND-63](../jedag/vnd-63-het-dagplan-en-de-regels-op-locatie.md)).
- **Routes, functie of taak:** `planVan` (`vandaag/moment.mjs:139`), `zaakUit` (`vandaag/moment.mjs:130`), `morgenVan` (`vandaag/moment.mjs:170`).
- **Regels:**
  - Zonder titel: sport, privé, vlucht en alles vanaf `PRIVE_VANAF` = 18:00; een afspraak zonder zakelijk kenmerk heet `eigen` (`vandaag/moment.mjs:114`, `vandaag/moment.mjs:143-147`).
  - Zakelijk kenmerk: werkblok, training of sales, een call, twee of meer gasten, een fysieke plek met een klant, of een collega vooraan (`vandaag/moment.mjs:103-104`).
  - Een dubbel op hetzelfde begin telt één keer; de echte uitnodiging wint van een HOLD-item (`vandaag/moment.mjs:115-122`, `vandaag/moment.mjs:141`).
  - De zaak komt uit de markering van DZT Mail, nooit uit de beschrijving (`vandaag/moment.mjs:124-133`).
  - Een id alleen bij een zakelijke afspraak die een meeting mag zijn (`zakelijkVoorChief`) (`vandaag/moment.mjs:134-138`, `dag/routes.mjs:473`).
  - Morgen: dagsoort, hooguit vier zakelijke afspraken vóór 19:00 en het vertrek; bij een vlucht alleen de tijd (`vandaag/moment.mjs:165-177`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets-moment.mjs:56`, `vandaag/toets-moment.mjs:76`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `planVan`, `zakelijk`, `dubbel`, `ZAAK`, `zaakUit` | `vandaag/moment.mjs:98-150` |
