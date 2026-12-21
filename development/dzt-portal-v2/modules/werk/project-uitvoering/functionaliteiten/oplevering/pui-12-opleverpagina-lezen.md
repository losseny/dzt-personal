# PUI-12 De opleverpagina lezen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de collega opent de opleverpagina van een project en ziet de punten per groep: de projecttaken op fase, de regels van offertes met akkoord en eigen punten, met hun uitkomst en opmerking.
- **Stand in v1:** per project (PUI-11) en achter de flag `werk` (beginwaarde false, `migraties/1020-werk.sql:135`; `oplevering/oplevering.mjs:214`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`, geen agent (`oplevering/oplevering.mjs:214`).
- **Schermen:** pagina `/oplevering#<project>` (`server.mjs:1226`, `oplevering/oplevering.html`, `oplevering/scherm.js:198-208`), ook op `support.` en `projecten.` (`server.mjs:251`). Zonder toegang of zonder oplevering: een vaste melding (`oplevering/scherm.js:201-203`).
- **Routes, functie of taak:** `GET /api/oplevering/:id` (`oplevering/oplevering.mjs:301-306`); `puntenVan` (`oplevering/oplevering.mjs:148-154`), `puntenUit` (`oplevering/oplevering.mjs:51-63`).
- **Regels:**
  - De punten worden bij elk lezen opnieuw uit de bron gemaakt; opgeslagen wordt alleen wat de oplevering toevoegt (commentaar `oplevering/oplevering.mjs:7-10`).
  - Taken: `projectstap` zonder `orderstatus` en zonder titel die met `Inkoop:` begint, op volgorde van fase en nummer (`oplevering/oplevering.mjs:149-150`).
  - Offerteregels: van offertes met status `akkoord` op dit project, alleen de omschrijving, hooguit 999 regels per offerte (`oplevering/oplevering.mjs:151`, `oplevering/oplevering.mjs:59-60`).
  - Een bedrag in de tekst gaat eruit (`zonderBedrag`, `oplevering/oplevering.mjs:45`); titels hooguit 300 tekens; een punt zonder titel valt weg (`oplevering/oplevering.mjs:58-62`).
  - Sleutels: `taak:<id>`, `offerte:<id>:<regel>`, `hand:<nummer>` (`oplevering/oplevering.mjs:58-61`, `migraties/1229-oplevering.sql:30`).
  - Na het tekenen of afronden komen de punten uit de `snapshot` (`oplevering/oplevering.mjs:302`).
  - Het antwoord geeft ook de stand (hash), de mogelijke uitkomsten, of de lezer de eigenaar is en bij een vastgelegde oplevering wie, wanneer en het akkoord (`oplevering/oplevering.mjs:304-305`).
  - Het scherm toont de punten die meegaan per groep, een teller ingevuld en niet goed, de punten Niet in het rapport in een uitklapper en de extra regels uit het log (`oplevering/scherm.js:62-196`).
- **Gegevens:** leest `oplevering`, `oplevering_punt`, `projectstap`, `projectfase`, `offerte`, `project_log`, `project`, `klant`, `gebruiker`, `oplevering_akkoord`.
- **Toets:** `oplevering/toets.mjs:9-66` (puur), `oplevering/toets.mjs:122`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/oplevering/:id'`, `lees`, `opleveringVan` | `oplevering/oplevering.mjs:301`, `oplevering/oplevering.mjs:213`, `oplevering/oplevering.mjs:210` |
| `puntenVan`, `puntenUit`, `zonderBedrag` | `oplevering/oplevering.mjs:148`, `oplevering/oplevering.mjs:51`, `oplevering/oplevering.mjs:45` |
| `toon`, `teken` | `oplevering/scherm.js:198`, `oplevering/scherm.js:62` |
