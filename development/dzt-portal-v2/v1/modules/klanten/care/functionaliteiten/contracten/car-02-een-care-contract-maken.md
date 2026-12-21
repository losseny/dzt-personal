# CAR-02 Een Care-contract maken

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een contract op een project vastleggen: omschrijving (komt op de factuur), periode (maand, kwartaal of jaar), vast bedrag per periode, inbegrepen uren, start en optioneel einde, optioneel een andere klant die de factuur krijgt. Daarbij de velden van de Care-reis (CAR-06). Het project gaat daarna als Care rekenen.
- **Stand in v1:** aan (`care.mjs:149-167`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven` (`care.mjs:72`, `care.mjs:150`); alleen het account van de eigenaar houdt dit recht (`server.mjs:322`, `server.mjs:524`).
- **Schermen:** Sales, Facturen, Care-contracten, knop plus en het venster Nieuw Care-contract (`sales/schermen.js:1850-1851`, `sales/schermen.js:1855-1891`); het doorloopmenu Care-klant maken (CAR-04); het akkoord op een Care-offerte (CAR-03).
- **Routes, functie of taak:** `POST /api/care` (`care.mjs:149`).
- **Regels:** `invoer` (`care.mjs:74-83`): een project-id; omschrijving van 2 tot 200 tekens; periode `maand`, `kwartaal` of `jaar`; `bedrag_cent` als tekst van 1 tot 12 cijfers; `inbegrepen_min` een geheel getal van 0 tot 525600; `van` op de eerste van een maand; `tot` leeg of op of na `van`; `factuur_klant_id` leeg of een id. Het project moet bestaan (`care.mjs:151-152`). Is de factuurklant gelijk aan de klant van het project, dan wordt het veld leeg; een andere factuurklant moet bestaan (`care.mjs:153-154`). Geen overlap met een ander contract op hetzelfde project, anders 409 (`care.mjs:103-105`, `care.mjs:155`). De start moet na de laatste uurdatum liggen die al op een (ook concept-)factuur staat, anders 409 (`care.mjs:157-159`). Is `project.facturatiemodel` niet `care`, dan wordt het `care` (`care.mjs:161`). `klant_id` van het contract is de klant van het project (`care.mjs:162-163`). Audit `care.aangemaakt` met project, periode, bedrag, uren en start (`care.mjs:165`).
- **Gegevens:** schrijft `care_contract`, `project`; leest `project`, `klant`, `uur`, `factuur_regel`, `gebruiker` en `rol_permissie` (via `TEAM`, CAR-06).
- **Toets:** `toets.mjs:838-843` (403 voor finance, start op de eerste, project rekent als Care), `toets.mjs:2970-2974` (start na gefactureerde uren, overlap); `care/toets.mjs:167`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/care'`, `invoer`, `geenOverlap` | `care.mjs:149`, `care.mjs:74`, `care.mjs:103` |
| `careVenster` | `sales/schermen.js:1855` |
