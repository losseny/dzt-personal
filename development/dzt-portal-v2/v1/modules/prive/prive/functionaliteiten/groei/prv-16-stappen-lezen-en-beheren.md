# PRV-16 Groei: stappen lezen en beheren

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een stap is een doel, een gewoonte of een todo, met status, streefdatum, een uitleg ("zo doe je het"), een afvinklijst en
  het antwoord van de eigenaar op de coachvraag. Een stap opent in leesstand; aanpassen is een aparte knop. Toevoegen vraagt alleen een
  titel. Ook: Klaar of Heropen, naar een andere fase en verwijderen.
- **Stand in v1:** achter de flag `cc.groei` (false, `migraties/605-groei.sql:74`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#groei`: de leesstand (`grStapVenster`, `grLeesTeken`, `app.js:9437-9519`) met het antwoord inspreken of typen
  (`app.js:9484-9487`) en Klaar of Heropen (`app.js:9493-9499`); aanpassen (`grAanpassen`, `app.js:9520`); Nieuwe stap
  (`grNieuwVenster`, `app.js:9563`, knop + Stap `app.js:9790`).
- **Routes, functie of taak:** `POST /api/groei` met `{ stap }` (`groei/routes.mjs:182-190`), `{ stapWijzig }` (`groei/routes.mjs:191-204`)
  of `{ stapWeg }` (`groei/routes.mjs:205-209`); `stapVelden` (`groei/routes.mjs:41-53`).
- **Regels:**
  - Alleen de velden `titel`, `soort`, `hoe`, `lijst`, `status`, `datum`, `fase_id`, `antwoord` (`groei/routes.mjs:43`).
  - Titel 1 tot 200 tekens; soort `doel`, `gewoonte` of `todo`; status `open`, `bezig` of `klaar`; uitleg hooguit 3000 tekens; antwoord
    hooguit 4000; afvinklijst hooguit 20 punten van 1 tot 200 tekens (`groei/routes.mjs:20-21`, `groei/routes.mjs:33-39`,
    `groei/routes.mjs:44-51`).
  - Een nieuwe stap draagt een `sleutel` (uuid) van het toestel; dubbel opslaan blijft één stap (`groei/routes.mjs:184`,
    `groei/routes.mjs:92`); zonder soort wordt het `todo`, zonder status `open` (`groei/routes.mjs:93`).
  - Wijzigen en verwijderen vragen id en `row_version`; verouderd = 409 (`groei/routes.mjs:82-87`).
  - Naar een andere fase: de stap komt onderaan die fase (`groei/routes.mjs:196-199`).
- **Gegevens:** schrijft `personal_groei.stap`; leest `personal_groei.fase`.
- **Toets:** `groei/toets.mjs:187`, `groei/toets.mjs:206`, `groei/toets.mjs:235`.
- **Zekerheid:** `[gecontroleerd]` voor de routes; de schermfuncties zijn op hun kop en de aanroepen gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `stapVelden`, `stapVan`, `voegStapToe` | `groei/routes.mjs:41`, `82`, `89` |
| `case 'stap'`, `'stapWijzig'`, `'stapWeg'` | `groei/routes.mjs:182`, `191`, `205` |
| `grStapVenster`, `grLeesTeken`, `grAanpassen`, `grNieuwVenster` | `app.js:9437`, `9442`, `9520`, `9563` |
