# NOT-01 De lijst van notities en zoeken

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker ziet de notities die hij mag zien, de nieuwste bovenaan, met titel, project, klant, maker, laatste wijziging en het begin van de tekst. Hij kan zoeken op een woord in titel, tekst of projectnaam en filteren op een project of op "geen project".
- **Stand in v1:** aan; geen vlag in de route (`notities.mjs:90-106`). Op `app.dztechnologies.dev` stuurt Command het scherm door naar het portaal als Command op het portaal draait (`app.js:111-120`, `app.js:389-390`).
- **Wie:** `notitie.schrijven` (`notities.mjs:73`, `notities.mjs:91`). Op de host van het portaal alleen de eigenaar (`server.mjs:1550`; het scherm vraagt `ik.command`, `portaal/portaal.js:2792`).
- **Schermen:** Command `#notities` (`toonNotities`, `app.js:2057`; de lijst links in `notitieZij`, `app.js:2031-2055`, per klant gegroepeerd, zonder klant "Algemeen", zoeken met een wachttijd van 300 ms, `app.js:2050`); portaal `/#notities` (`notitiesScherm`, `portaal/portaal.js:2217-2235`); menu-item in Command (`app.js:246`) en in de schil (`dzt-schil.js:682`); tegel in Alles (`app.js:534`).
- **Routes, functie of taak:** `GET /api/notities` zonder `sinds` (`notities.mjs:90-106`). Met `sinds` zie [NOT-11](not-11-synchronisatie-en-offline-kopie-in-command.md).
- **Regels:** `project` is leeg, `geen` of een getal van 1 tot 9 cijfers, anders 400 (`notities.mjs:94`). Alleen niet-verwijderde notities die zichtbaar zijn volgens `ZICHTBAAR` (`notities.mjs:101`, `notities.mjs:42`). Zoeken met `ILIKE` op titel, tekst en projectnaam; `%`, `_` en `\` in de zoekterm worden ontsnapt (`notities.mjs:103-104`). Hooguit 300 rijen, gesorteerd op `gewijzigd_op` aflopend; het begin is de eerste 240 tekens (`notities.mjs:100`, `notities.mjs:104`). Het antwoord bevat ook `nu`, de tijd van de database (`notities.mjs:95`, `notities.mjs:105`). De lijst toont "privé" en "te beoordelen" bij een ingesproken notitie (`app.js:2044`).
- **Gegevens:** leest `notitie`, `project`, `klant`, `gebruiker`, `stem_notitie` (`notities.mjs:47`).
- **Toets:** `toets.mjs:2290` (blok notities).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/notities'`, `KOLOMMEN`, `VAN`, `ZICHTBAAR` | `notities.mjs:90`, `notities.mjs:45`, `notities.mjs:47`, `notities.mjs:42` |
| `notitieZij`, `toonNotities`, `notitiesScherm` | `app.js:2031`, `app.js:2057`, `portaal/portaal.js:2217` |
