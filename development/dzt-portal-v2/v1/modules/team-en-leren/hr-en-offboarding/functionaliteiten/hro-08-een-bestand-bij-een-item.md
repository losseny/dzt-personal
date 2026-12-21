# HRO-08 Een bestand bij een item

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een item hoort hooguit één bestand (PDF, JPG, PNG, WEBP of Word). De eigenaar voegt het toe, vervangt het, haalt het eraf of opent het.
- **Stand in v1:** aan.
- **Wie:** alleen de eigenaar. Claude zet geen bestanden: het schema van `hr_schrijven` kent geen veld `bestand` (`mcp-tools.mjs:684-690`; commentaar `mcp-tools.mjs:644`).
- **Schermen:** portaal `/#hr/<id>`: een bestandsveld in het venster van een item, met "Bestand eraf halen" als er al een is (`portaal/portaal.js:2687-2688`, `portaal/portaal.js:2693-2698`); een link "Open <naam>" bij het item (`portaal/portaal.js:2721`).
- **Routes, functie of taak:** het veld `bestand` in `POST /api/hr/:id/item` en `PUT /api/hritem/:id` (`keurBestand`, `hr/kern.mjs:60-72`); `GET /api/hritem/:id/bestand` (`hr/routes.mjs:141`).
- **Regels:**
  - Het bestand komt als `{ naam, type, data }` met `data` in base64; `null` haalt het eraf (`hr/kern.mjs:59-63`, `hr/kern.mjs:66`).
  - Alleen de vijf typen in `BESTANDTYPEN` (`hr/kern.mjs:15`, `hr/kern.mjs:65`); niet leeg; hooguit `MAX_BESTAND` = 7000000 bytes (`hr/kern.mjs:16`, `hr/kern.mjs:68-69`).
  - Het type wordt uit de eerste bytes bepaald en moet gelijk zijn aan het opgegeven type (`hr/kern.mjs:51-57`, `hr/kern.mjs:70`).
  - Tekens die niet in een bestandsnaam horen worden `_` (`hr/kern.mjs:71`).
  - De server neemt voor deze twee paden een invoer tot 9500000 bytes aan (`server.mjs:1621`).
  - De database eist dat naam, type en inhoud samen bestaan of samen leeg zijn (`migraties/1323-hr.sql:35-38`, `migraties/1323-hr.sql:44`).
  - Openen geeft het bestand met de kop `content-security-policy: sandbox`; zonder bestand of onbekend 404 (`hr/routes.mjs:143-146`).
  - Het scherm weigert zelf een bestand boven 7000000 bytes (`portaal/portaal.js:2595`).
- **Gegevens:** schrijft en leest `hr_item.bestandsnaam`, `bestandtype`, `bestand`.
- **Toets:** `hr/toets.mjs:19-22` (keuring), `hr/toets.mjs:117-121` (sandbox, een andere admin 404).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurBestand`, `soortUitBytes`, `'GET /api/hritem/:id/bestand'`, `hrBestand` | `hr/kern.mjs:60`, `hr/kern.mjs:53`, `hr/routes.mjs:141`, `portaal/portaal.js:2594` |
