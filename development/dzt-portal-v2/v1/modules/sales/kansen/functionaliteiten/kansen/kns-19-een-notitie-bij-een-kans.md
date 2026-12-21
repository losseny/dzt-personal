# KNS-19 Een notitie bij een kans

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een vrije notitie bij een kans bewaren; notities staan nieuwste eerst met auteur en tijd.
- **Stand in v1:** aan; zie KNS-13 voor de flag. `[gecontroleerd]`.
- **Wie:** de eigenaar altijd; een ander alleen met de flag `sales.eigen_pipeline` aan en het recht `deal.schrijven`; nooit het agent-account (`salesdb/kansen.mjs:255-260`).
- **Schermen:** DZT Sales › kans › Notities (`salesapp/salesapp.js:599-603`).
- **Routes, functie of taak:** `POST /api/kansen/:id/notitie { tekst }` (`salesdb/kansen.mjs:320-330`).
- **Regels:** alleen het veld `tekst`, 1 tot 4000 tekens (`salesdb/kansen.mjs:322-323`). De auteur is de naam of het e-mailadres van de schrijver (`salesdb/kansen.mjs:135`, `salesdb/kansen.mjs:326`). Historie `notitie` met het id; audit `deal.notitie` zonder tekst (`salesdb/kansen.mjs:327-328`). Niet idempotent: er is geen opdracht (`salesdb/kansen.mjs:320-330`). De app mag een notitie niet wijzigen of wissen (`migraties/1166-saleskansen.sql:95`).
- **Gegevens:** schrijft `deal_notitie`, `deal_historie`, `audit_event`.
- **Toets:** geen toets gevonden die de notitie apart dekt.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/kansen/:id/notitie'`, `auteur` | `salesdb/kansen.mjs:320`, `salesdb/kansen.mjs:135` |
