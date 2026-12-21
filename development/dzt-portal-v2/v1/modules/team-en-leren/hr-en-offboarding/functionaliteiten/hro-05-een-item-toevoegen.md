# HRO-05 Een item toevoegen

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zet een item in een van de acht mappen: titel, tekst, datum, deadline, status, bij plus en min een categorie en optioneel een bestand.
- **Stand in v1:** aan (`hr/routes.mjs:104-121`).
- **Wie:** alleen de eigenaar; Claude via `hr_schrijven` (HRO-11).
- **Schermen:** portaal `/#hr/<id>`, knop "Nieuw in <map>" met een venster (`itemVenster`, `portaal/portaal.js:2680-2703`, `portaal/portaal.js:2749`).
- **Routes, functie of taak:** `POST /api/hr/:id/item` (`hr/routes.mjs:104`); keuring `keurItem` (`hr/kern.mjs:75-95`).
- **Regels:**
  - Map verplicht, een van `dossier`, `leerdoel`, `afspraak`, `gesprek`, `actie`, `document`, `plus`, `min` (`hr/kern.mjs:8`, `hr/kern.mjs:79`).
  - Titel 2 tot 300 tekens, tekst tot 50000 (`hr/kern.mjs:80-81`); status `open`, `lopend`, `klaar` of `vervallen` (`hr/kern.mjs:14`, `hr/kern.mjs:83`); `bron` `hand` of `claude` (`hr/kern.mjs:85`); onbekende velden 400 (`hr/kern.mjs:77`).
  - De map van de medewerker moet bestaan, anders 404 (`hr/routes.mjs:107`).
  - Een categorie alleen bij plus of min (`hr/routes.mjs:34`, `hr/routes.mjs:108`).
  - Dezelfde `opdracht_id` (een UUID) geeft het bestaande item terug met `al: true`; hoort die bij een andere map, dan 409 (`hr/kern.mjs:87-91`, `hr/routes.mjs:109-112`; uniek in de database, `migraties/1323-hr.sql:39`). Het venster maakt per keer openen een eigen `opdracht_id` (`portaal/portaal.js:2689`).
  - Zonder status: `klaar` bij plus en min, anders `open`; zonder bron `hand` (`hr/routes.mjs:113`, `hr/routes.mjs:116`).
  - Het venster zet de datum op vandaag (`portaal/portaal.js:2684`).
  - Audit `hr.item` met medewerker-id, map en bron, zonder inhoud (`hr/routes.mjs:119`).
  - HR maakt geen bon in `command_receipt` (`server.mjs:1137`).
- **Gegevens:** schrijft `hr_item`; leest `hr_medewerker`.
- **Toets:** `hr/toets.mjs:15-18`, `hr/toets.mjs:111-113` (dezelfde `opdracht_id`), `hr/toets.mjs:155-158` (audit en geen bon).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/hr/:id/item'`, `keurItem`, `itemVenster` | `hr/routes.mjs:104`, `hr/kern.mjs:75`, `portaal/portaal.js:2680` |
