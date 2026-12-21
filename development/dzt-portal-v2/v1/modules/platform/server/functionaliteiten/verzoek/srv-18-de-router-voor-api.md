# SRV-18 De router voor /api

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een verzoek op `/api/...` wordt op methode en pad gekoppeld aan één functie uit de routetabel. De router leest de body, bouwt de context en zet het antwoord om in JSON, een bestand of een doorverwijzing.
- **Stand in v1:** aan.
- **Wie:** elk aangemeld verzoek dat de sloten is gepasseerd.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** het slot van de afhandeling (`server.mjs:1616-1645`); `lees` (`server.mjs:1103-1110`).
- **Regels:**
  - Het pad moet passen op `/api/<kleine letters>`, optioneel `/<1 tot 9 cijfers>` en optioneel `/<kleine letters>`. De sleutel in de tabel is `METHODE /api/x`, `METHODE /api/x/:id` of `METHODE /api/x/:id/y` (`server.mjs:1616-1617`). Geen route: 404 `onbekend` (`server.mjs:1618`).
  - Elke methode behalve GET telt als wijzigend en krijgt de CSRF-controle (`server.mjs:1619-1620`).
  - GET en DELETE lezen geen body. Anders moet de body een JSON-object zijn; leeg geeft een leeg object; geen JSON of geen object geeft 400; te groot geeft 413 (`server.mjs:1103-1110`, `server.mjs:1621`).
  - De grens op de body is 65.536 bytes, met hogere grenzen voor een vaste lijst van paden (`server.mjs:1621`):

| Grens in bytes | Paden |
|---|---|
| 300.000 | `/api/learningkennisschrijf`, `/api/oplevering/:id/tekenen` |
| 400.000 | `/api/notities`, `/api/notities/:id` |
| 2.000.000 | `/api/content/:id` |
| 2.700.000 | `/api/learningkennisbijlage` |
| 4.200.000 | `/api/amexinvoer`, `/api/urenimport`, `/api/urenvoorbeeld`, `/api/financienhistorie` |
| 4.300.000 | `/api/projectdocengineering/:id` |
| 6.000.000 | `/api/learning` |
| 7.100.000 | `/api/profielfoto`, `/api/notitiefoto`, `/api/ontvangstbinnen`, `/api/projectdocrij/:id/foto`, `/api/projectdocmodel/:id`, `/api/marketing/:id/beeld` |
| 9.000.000 | `/api/declaraties`, `/api/declaraties/:id`, `/api/offertevoorbeeld`, `/api/offerteimport`, `/api/leren`, `/api/projectdoctekeningen/:id` |
| 9.500.000 | `/api/hr/:id/item`, `/api/hritem/:id` |
| 12.000.000 | `/api/bankinvoer` |
| 14.500.000 | `/api/producten/:id/media`, `/api/offertes/:id/tekeningen`, `/api/offertes/:id/web`, `/api/documenten`, `/api/werkprojecten/:id/klantdocument`, `/api/werkklant/:id/documenthtml`, `/api/pakbon/:id/getekend` |
| 17.000.000 | `/api/werk/:id/opmerking`, `/api/projectstappen/:id/opmerkingen` |
| 20.000.000 | `/api/learningkennisaanpassen` |

  - De context voor een route: `ik`, `q` (de zoekparameters), `b` (de body), `id`, `basis`, `sleutel` (de `Idempotency-Key`), `opPortaal`, `opSupport`, `geschreven` en `c` (`server.mjs:1622-1623`, `server.mjs:1635-1636`).
  - `geschreven` komt uit de kop `x-dzt-geschreven`: alleen een tijd tussen 14 dagen terug en nu; een tijd in de toekomst telt als nu; anders `null` (`server.mjs:1121-1123`).
  - Een leesroute krijgt de pool als `c`; een wijzigende route loopt via `muteer` en krijgt de verbinding van de transactie (`server.mjs:1634-1636`, SRV-19).
  - Na een wijzigend verzoek roept de router `openLijst.vergeet()` aan, behalve voor `/api/onderweg`, `/api/afstand` en `/api/naarhuis` (`server.mjs:1637`).
  - Antwoordvormen: `{ redirect }` wordt 302; `{ bestand, type, naam }` wordt het bestand met `content-disposition: inline` en een opgeschoonde naam; al het andere wordt JSON met 200 (`server.mjs:1638-1645`).
  - `GET /api/rapport` met de parameter `csv` wordt in de router zelf afgehandeld (`server.mjs:1624-1633`, SRV-30).
- **Gegevens:** geen eigen tabellen.
- **Toets:** `toets.mjs` gebruikt de router bij elke aanroep; geen aparte toets van de grenzen op de body gevonden in de gelezen kopregels.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Koppelen van pad aan route | `server.mjs:1616-1618` |
| `lees` | `server.mjs:1103` |
| Grenzen op de body | `server.mjs:1621` |
| `geschrevenOp` | `server.mjs:1123` |
| Antwoordvormen | `server.mjs:1638-1645` |
