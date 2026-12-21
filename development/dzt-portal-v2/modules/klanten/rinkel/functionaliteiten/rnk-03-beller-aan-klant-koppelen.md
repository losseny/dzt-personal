# RNK-03 De beller aan een klant koppelen

**Module:** [Rinkel](../rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een inkomend gesprek zoekt het portaal het nummer van de beller op bij de klanten en hun contactpersonen. Alleen als precies
  één klant van DZT past, is de beller herkend; dan is ook de naam van de contactpersoon bekend als het nummer van een contactpersoon was.
- **Stand in v1:** aan; geen flag in deze module. De klantdata komt uit Notion of, met de vlag `crm.postgres` aan, uit PostgreSQL
  (`klanten/routes.mjs:70`, `migraties/1216-crm.sql:5`, `migraties/1216-crm.sql:21`; dat deel hoort bij de module van `klanten/`).
- **Wie:** geen gebruiker (onderdeel van RNK-01).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `POST /api/rinkel/<sleutel>` met het veld `from` (`rinkel/routes.mjs:41-45`); `wieBelt(nr, data, notionKlant)`
  (`rinkel/kern.mjs:17-32`).
- **Regels:**
  - `from` moet tekst zijn (`rinkel/routes.mjs:41`).
  - De koppeling Notion-klant naar DZT-klant komt uit `externe_ref` met `bron = 'notion'`, `intern_type = 'klant'` en de scope van de
    Notion-bron Klanten (`rinkel/routes.mjs:43`, `koppeling.mjs:19`).
  - De klantdata is `klantData()` (`rinkel/routes.mjs:44`), dat is `notionData` uit de module van `klanten/` (`server.mjs:597`). Die geeft
    `null` zonder Notion-sleutel en met `crm.postgres` uit (`klanten/routes.mjs:70`); dan is er nooit een treffer (`rinkel/kern.mjs:19`). De
    lezing is in het geheugen hooguit 10 minuten oud voordat een nieuwe start; bij de eerste lezing wordt hooguit 7 seconden gewacht
    (`klanten/routes.mjs:35`, `klanten/routes.mjs:71-80`).
  - Er wordt vergeleken met het nummer van de klant zelf (`rinkel/kern.mjs:21-24`) en met het nummer van elke contactpersoon, voor elke klant
    waaraan die contactpersoon hangt (`rinkel/kern.mjs:25-28`). Alleen contactpersonen met een gekoppelde klant worden gelezen
    (`klanten/routes.mjs:61`).
  - Een klant zonder koppeling in `externe_ref` telt niet mee (`rinkel/kern.mjs:22-23`, `rinkel/kern.mjs:27`).
  - Passen nul of meer dan één DZT-klant, dan is er geen treffer (`rinkel/kern.mjs:29`); volgens het commentaar is een gedeeld nummer twijfel
    (`rinkel/kern.mjs:14-15`).
  - Passen meer contactpersonen van dezelfde klant, dan geldt de naam van de laatste in de lijst (`rinkel/kern.mjs:27`).
  - Geen treffer: de uitkomst `geen_klant` en er wordt niets bewaard (`rinkel/routes.mjs:45`).
- **Gegevens:** leest `externe_ref`; leest de klantdata via `klantData` (Notion of `crm_pagina`, zie [koppelingen](../koppelingen.md)).
- **Toets:** `rinkel/toets.mjs:12-19` (klantnummer, contactnummer, gedeeld nummer, contact zonder klant, onbekend); `rinkel/toets.mjs:60`.
- **Zekerheid:** `[gecontroleerd]`; de vorm van de data uit `crm_pagina` niet nagelopen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wieBelt` | `rinkel/kern.mjs:17` |
| De koppeling uit `externe_ref` | `rinkel/routes.mjs:43` |
| `notionData` (klantdata) | `klanten/routes.mjs:69` |
| `telefoon` van klant en contact | `klanten/kern.mjs:49`, `klanten/kern.mjs:62` |
