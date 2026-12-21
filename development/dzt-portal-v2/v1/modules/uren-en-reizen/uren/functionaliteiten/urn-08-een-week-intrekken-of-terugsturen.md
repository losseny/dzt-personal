# URN-08 Een week intrekken of terugsturen

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker trekt zijn ingediende week in, of een beoordelaar stuurt hem terug met een reden. De week is daarna weer te wijzigen.
- **Stand in v1:** aan; geen flag in de code van de route (`uren.mjs:839-852`). De knoppen in Command horen bij het scherm `#uren`, dat is doorgestuurd (`app.js:121`, `app.js:389-390`, `app.js:129-143`; zie URN-45). `[gecontroleerd]`.
- **Wie:** de medewerker zelf met `uur.eigen`; een ander met `uur.goedkeuren`.
- **Schermen:** Command (`app.js:743`, `terugstuurVenster` op `app.js:1229-1238`); Uren-app (Intrekken op `urenapp/urenapp.js:573-577`, Terugsturen in Rapport op `urenapp/urenapp.js:1198-1199`).
- **Routes, functie of taak:** `POST /api/terugsturen` (`uren.mjs:839-852`).
- **Regels:** alleen een week met status `ingediend`; een goedgekeurde week geeft 409 (`uren.mjs:846`). Een beoordelaar geeft een reden van hooguit 500 tekens (`uren.mjs:844`); zonder reden van de medewerker zelf wordt de reden `ingetrokken door de medewerker` (`uren.mjs:847`). Voor een stagiair geldt de keurder-regel (`uren.mjs:843`). De status wordt `teruggestuurd` (`uren.mjs:848-849`). Audit `week.ingetrokken` of `week.teruggestuurd` (`uren.mjs:850`).
- **Gegevens:** schrijft `uur_week`.
- **Toets:** `toets.mjs:453`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/terugsturen'`, `terugstuurVenster` | `uren.mjs:839`, `app.js:1229` |
