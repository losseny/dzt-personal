# PRV-19 Groei: de coach van de dag en Formuleer met de coach

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke dag een vaste zin en een vaste vraag van de coach, een aanwijzing voor de volgende stap en een korte duw over de
  gewoontes. Formuleer met de coach is een formulier dat van een wens een gewoonte, een doel of een todo maakt en die als stap opslaat.
  De coach is code, geen model.
- **Stand in v1:** achter de flag `cc.groei` (false, `migraties/605-groei.sql:74`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#groei`, de kaart Je coach met de knop Formuleer met de coach (`app.js:9751-9760`), de volgende stap
  (`app.js:9731`, `app.js:9756-9757`), de duw (`app.js:9736-9739`); het venster (`grCoachVenster`, `app.js:9584-9662`).
- **Routes, functie of taak:** `coachVan` in `GET /api/groei` (`groei/routes.mjs:30-31`, `groei/routes.mjs:75`); Formuleer schrijft
  via `POST /api/groei` met `{ stap }` en zo nodig `{ kompas }` (`app.js:9650-9651`).
- **Regels:**
  - Zin en vraag hangen af van het dagnummer, zodat ze een hele dag gelijk blijven (`groei/routes.mjs:28`, `groei/routes.mjs:30-31`);
    de teksten staan in `COACHZINNEN` en `COACHVRAGEN` (`groei/start.mjs:145`, `groei/start.mjs:185`, inhoud niet overgenomen).
  - De volgende stap, de reeksen en de aanmoediging rekent het scherm uit (`app.js:9355-9359`, `app.js:9729-9739`).
  - Bij een gewoonte kan het formulier ook het kompas bijwerken als het vinkje daarvoor aan staat (`app.js:9651`).
- **Gegevens:** schrijft `personal_groei.stap` en zo nodig `personal_groei.roadmap`.
- **Toets:** `groei/toets.mjs:32`.
- **Zekerheid:** `[gecontroleerd]` voor wat de server doet; de keuzes in het formulier zelf zijn niet regel voor regel nagelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `coachVan` | `groei/routes.mjs:31` |
| `COACHZINNEN`, `COACHVRAGEN` | `groei/start.mjs:145`, `groei/start.mjs:185` |
| `grCoachVenster` | `app.js:9584` |
