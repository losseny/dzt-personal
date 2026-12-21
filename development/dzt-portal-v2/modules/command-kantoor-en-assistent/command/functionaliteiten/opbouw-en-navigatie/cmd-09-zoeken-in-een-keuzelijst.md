# CMD-09 Zoeken in een keuzelijst

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een keuzelijst met `data-zoek` krijgt vanzelf een zoekveld ervoor; elk getypt woord moet in de naam staan, hoofdletters en
  accenten tellen niet.
- **Stand in v1:** aan voor elke `select[data-zoek=""]` die op het scherm komt.
- **Wie:** iedereen.
- **Schermen:** elk scherm met zo'n keuzelijst, bijvoorbeeld het notitievenster op de klantkaart (`app.js:501`).
- **Routes, functie of taak:** `maakZoekbaar` en één `MutationObserver` op de hele pagina (`app.js:471-489`).
- **Regels:**
  - Keuzes zonder getal als waarde (Geen, Algemeen, Nieuw project) blijven altijd staan (`app.js:480`).
  - Valt de gekozen waarde weg, dan kiest het veld de eerste die overblijft en meldt een `change` (`app.js:483-484`).
  - Enter in het zoekveld gaat naar de lijst (`app.js:486`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ZOEKNORM`, `maakZoekbaar` | `app.js:471-488` |
| De waarnemer | `app.js:489` |
