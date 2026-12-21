# URN-14 Overzicht van uren en CSV

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** totalen in minuten per klant, project, medewerker en taak, met het factureerbare en het inbegrepen deel; als CSV een regel per uur.
- **Stand in v1:** aan voor de route; geen flag in de code van de route (`server.mjs:732-743`, `server.mjs:1624-1633`). Het scherm Overzicht in Command is doorgestuurd: `overzicht` opent `/urenapp#rapport` (`app.js:122`, `app.js:389-390`); `app.dztechnologies.dev` stuurt de eigenaar altijd en een ander zonder eigen Google-sessie naar het portaal, alleen met verbinding en een lege wachtrij (`app.js:129-143`, `app.js:6478`). `[gecontroleerd]`.
- **Wie:** iedereen zijn eigen uren; met `rapport.alle` alle medewerkers.
- **Schermen:** Command, scherm Overzicht (`app.js:1653-1677`); op het portaal stuurt `#overzicht` door naar `/urenapp#rapport` (`app.js:121-122`).
- **Routes, functie of taak:** `GET /api/rapport?van=&tot=` (`server.mjs:732-743`); `GET /api/rapport?van=&tot=&csv` wordt buiten de routetabel afgehandeld (`server.mjs:1624-1633`).
- **Regels:** periode hooguit 400 dagen (`server.mjs:557-561`). De CSV heeft de kolommen Datum, Medewerker, Klant, Project, Taak, Minuten, Uren, Factureerbaar, Kwalificatie, Weekstatus, Notitie en Factuur; met `tarief.lezen` ook de twee tariefkolommen (`server.mjs:1628-1631`).
- **Gegevens:** leest `uur`, `gebruiker`, `project`, `klant`, `taak`.
- **Toets:** `toets.mjs:445` (CSV), `toets.mjs:352`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/rapport'`, de CSV-tak in de verdeler, `toonOverzicht` | `server.mjs:732`, `server.mjs:1624`, `app.js:1653` |
