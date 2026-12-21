# DEC-03 Een bon aanpassen

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker past zijn eigen bon aan zolang de week open is: alles behalve de datum, eventueel met een nieuw bestand.
- **Stand in v1:** aan; geen flag (`declaraties.mjs:94-111`).
- **Wie:** `decl.eigen`, alleen de eigen bon; een andere bon geeft 404 (`declaraties.mjs:60`).
- **Schermen:** het bonvenster in Command (`app.js:1937`) en in de Uren-app (`urenapp/urenapp.js:255`).
- **Routes, functie of taak:** `PUT /api/declaraties/:id` (`declaraties.mjs:94`); `wijzigbaar` (`declaraties.mjs:58-64`).
- **Regels:**
  - De rij wordt vergrendeld; de week moet open zijn; een bon in een bundel buiten de schaduw geeft 409 (`declaraties.mjs:59-62`).
  - `row_version` moet gelijk zijn, anders 409 (`declaraties.mjs:96`).
  - De datum blijft die van de bon (`declaraties.mjs:97`).
  - Zonder nieuw bestand blijft het oude (`coalesce`, `declaraties.mjs:99`).
  - Een ander bedrag of een andere betaalwijze maakt de Amex-koppeling los; daarna wordt opnieuw gekoppeld (`declaraties.mjs:100`, `declaraties.mjs:104`).
  - Een andere soort dan parkeren maakt de rit los (`declaraties.mjs:100`).
  - Opslaan zet `concept` op false (DEC-08, `declaraties.mjs:101`).
  - Daarna opnieuw beoordelen met deze bon (DEC-17, `declaraties.mjs:108`) en logboek `declaratie.gewijzigd` met soort, betaald en de SHA van een nieuw bestand (`declaraties.mjs:109`).
- **Gegevens:** schrijft `declaratie`, `reis_plek` (DEC-08), `audit_event`; leest `uur_week`, `declaratie_bundel`.
- **Toets:** `toets.mjs:2160` (niet andermans bon), `toets.mjs:2166` (ingediende week), `toets.mjs:2269` (soort anders, rit los).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `PUT /api/declaraties/:id` | `declaraties.mjs:94-111` |
| `wijzigbaar` | `declaraties.mjs:58-64` |
| `inBundel` | `declaraties/bundel.mjs:44` |
