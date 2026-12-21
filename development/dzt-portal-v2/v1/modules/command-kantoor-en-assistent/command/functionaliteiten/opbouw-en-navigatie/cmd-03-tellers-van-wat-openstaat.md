# CMD-03 Tellers van wat openstaat

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** naast een menu-item staat een getal van wat er openstaat, rood als het dringend is; een ingeklapt kopje en de knop Menu in
  de onderbalk dragen de som.
- **Stand in v1:** aan.
- **Wie:** per teller een voorwaarde (`app.js:340-346`).
- **Schermen:** het menu ([CMD-02](cmd-02-het-menu-per-rol.md)) en Alles ([CMD-06](cmd-06-alles-elk-scherm-op-een-plek.md)).
- **Routes, functie of taak:** `TELLERS` en `ververTellers` (`app.js:338-357`). Gelezen routes: `GET /api/v1/inbox?filter=urgent` (Mail,
  niet voor de eigenaar), `GET /api/v1/concepten?teller=1`, `GET /api/opvolgen`, `GET /api/weken` van de laatste zeven weken voor
  iedereen (Beoordelen, telt `ingediend`), `GET /api/offboarding` (rood bij `sein === 'rood'`).
- **Regels:**
  - Hooguit eens per 5 minuten (`app.js:350`); opnieuw als de app weer in beeld komt (`app.js:358`).
  - Een bron die faalt geeft geen getal in plaats van een fout getal (`app.js:352-354`).
  - Het startscherm zet zijn eigen getal onder `vandaag` (aantal Nu) (`app.js:339`, `app.js:7547`).
- **Gegevens:** alleen in het geheugen (`st.tel`).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `TELLERS` | `app.js:338-347` |
| `ververTellers` | `app.js:349-357` |
