# NOT-07 Privé of gedeeld

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een notitie is gedeeld met iedereen met `notitie.schrijven` of privé (alleen de maker). Het agent-account (de koppeling namens de eigenaar) ziet nooit een privé-notitie.
- **Stand in v1:** aan (`notities.mjs:42-44`).
- **Wie:** alleen de maker zet een notitie privé of gedeeld (`notities.mjs:290`); het vinkje "Alleen voor mij" is voor anderen uitgeschakeld (`app.js:2159`).
- **Schermen:** vinkje "Alleen voor mij" in Command (`app.js:2270`) en het portaal (`portaal/portaal.js:2313`); het label "privé" in de lijst (`app.js:2044`).
- **Routes, functie of taak:** `ZICHTBAAR` en `kijker` in elke route van `notities.mjs` (`notities.mjs:42-44`); het veld `prive` in `POST` en `PUT /api/notities`.
- **Regels:** zichtbaar is `prive = false` of `gemaakt_door` is de kijker (`notities.mjs:42`). Voor het agent-account is de kijker 0, dus alleen gedeelde notities (`notities.mjs:44`). Een notitie met `meeting_dag` kan niet privé (`notities.mjs:291`). Een privé-notitie: geen todo (`notities.mjs:171`), niet in de dossierronde (`notitie-dossier.mjs:231`), niet in de AI-check (`notitie-ai.mjs:92`), niet in het klantdossier op de klantkaart (`notities.mjs:192`), in de Notion-kopie naar de prullenbak (`notion-notities.mjs:67`, `notion-notities.mjs:72`). Het scherm toont de dossierkaart niet bij een privé-notitie (`app.js:2268`, `app.js:2274`).
- **Gegevens:** `notitie.prive` (`migraties/020-notities.sql:11`).
- **Toets:** `toets.mjs:2290` (kop: "privé").
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ZICHTBAAR`, `kijker` | `notities.mjs:42`, `notities.mjs:44` |
