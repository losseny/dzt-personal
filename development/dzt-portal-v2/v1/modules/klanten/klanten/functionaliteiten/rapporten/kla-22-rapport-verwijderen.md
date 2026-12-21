# KLA-22 Rapport verwijderen

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een rapport definitief weghalen.
- **Stand in v1:** aan, zonder flag (`klanten/documenten.mjs:85-91`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`klanten/documenten.mjs:86`).
- **Schermen:** Command `#klant/<id>`, knop Verwijder bij een rapport, na een bevestiging (`app.js:8921-8924`).
- **Routes, functie of taak:** `DELETE /api/documenten/:id` (`klanten/documenten.mjs:85`).
- **Regels:** `DELETE` op de rij; 404 als hij niet bestaat (`klanten/documenten.mjs:87-88`); de vorige versies van de webpagina gaan mee (`ON DELETE CASCADE`, `migraties/1275-reisbudget-verslag-web.sql:16`); verwijzingen uit andere tabellen worden leeg (`ON DELETE SET NULL`, `migraties/1056-verslag.sql:12`, `migraties/1221-care-rapport.sql:27`, `migraties/1229-oplevering.sql:21`, `migraties/1301-pakbon.sql:14`). Audit `document.verwijderd` met alleen het id en de klant (`klanten/documenten.mjs:89`).
- **Gegevens:** verwijdert uit `klant_document`, `klant_document_versie`; schrijft `audit_event`.
- **Toets:** `klanten/toets-documenten.mjs:119`.
- **Zekerheid:** `[gecontroleerd]`. Of `migraties/1290-oplevering-akkoord.sql:56` (`document_id` zonder `ON DELETE`) het verwijderen tegenhoudt, is niet getoetst `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/documenten/:id'` | `klanten/documenten.mjs:85` |
