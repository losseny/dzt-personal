# SVC-12 Volgende stap, opvolgdatum en beoogde oplossing

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker legt zelf de volgende stap en een opvolgdatum vast (op Stand van zaken) en de beoogde oplossing (in In het kort). Leeg laten haalt ze weg.
- **Stand in v1:** achter `werk` en `werk.schrijver`. `[gecontroleerd]`.
- **Wie:** het team en een stagiair op zijn eigen ticket (`werk/routes.mjs:184-187`).
- **Schermen:** Leg vast of Wijzig bij Volgende stap (`werk/scherm.js:1115-1116`, `werk/scherm.js:1222-1228`); Leg vast bij Beoogde oplossing (`werk/scherm.js:1157`, `werk/scherm.js:1166-1171`); Neem over uit Leg uit met AI (`werk/scherm.js:1145-1149`).
- **Routes, functie of taak:** `PUT /api/werk/:id` met `volgende_stap`, `opvolg_op`, `oplossing` (`werk/routes.mjs:185-187`).
- **Regels:** volgende stap 1 tot 500 tekens of leeg; oplossing 1 tot 1000 tekens of leeg; een geldige datum of leeg (`werk/routes.mjs:185-187`). Elk komt als gebeurtenis in het werklog (`werk/routes.mjs:238`). Een opvolgdatum in het verleden op een open ticket staat rood met "(voorbij)" (`werk/scherm.js:1109`, `werk/scherm.js:1118`).
- **Gegevens:** schrijft `werkitem` (`volgende_stap`, `opvolg_op`, `oplossing`), `werkbericht`.
- **Toets:** `werk/toets-service.mjs` `[onbekend]` welk blok.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| velden in `wijzig` | `werk/routes.mjs:185-187` |
| `stapBladTicket`, `oplossingBlad` | `werk/scherm.js:1222`, `werk/scherm.js:1166` |
| kolommen | `migraties/1168-service-los.sql:6-7`, `migraties/1169-ticket-in-het-kort.sql:3` |
