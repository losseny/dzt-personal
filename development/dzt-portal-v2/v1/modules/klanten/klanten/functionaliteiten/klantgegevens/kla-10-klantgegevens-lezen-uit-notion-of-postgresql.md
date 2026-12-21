# KLA-10 Klantgegevens lezen uit Notion of PostgreSQL

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server leest het klantprofiel, de contactpersonen, de Notion-projecten en de contracten in één lezing en houdt die in het geheugen. De bron is Notion, de tabel `crm_pagina` of de tabellen `klant` en `klant_contact`, afhankelijk van twee flags; de vorm blijft die van Notion.
- **Stand in v1:** aan; de bron hangt af van `crm.postgres` (beginwaarde false, `migraties/1216-crm.sql:21-23`) en `crm.klanttabel` (beginwaarde false, `migraties/1283-klantprofiel-en-contacten.sql:22-23`). Met `crm.postgres` aan geeft `leesNotionBron` de vier bronnen uit PostgreSQL (`koppeling.mjs:44`); met `crm.klanttabel` ook aan komen klanten en contactpersonen uit `klant` en `klant_contact` (`klanten/crm-db.mjs:52`). `[gecontroleerd]` voor de code; de stand in productie is `[onbekend]`.
- **Wie:** geen scherm; elke route van deze module die klantgegevens toont roept dit aan.
- **Schermen:** geen scherm. Command toont "Notion gelezen om", "wordt gelezen" of "niet gelezen" (`app.js:8882-8883`).
- **Routes, functie of taak:** `notionData` en `laad` (`klanten/routes.mjs:54-81`), `refs` (`klanten/routes.mjs:84-89`), `leesCrm` en `uitTabel` (`klanten/crm-db.mjs:39-57`), de vormen `naarKlant`, `naarContact`, `naarProject`, `naarContract` (`klanten/kern.mjs:43-84`). `notionData` gaat ook naar het bord van Sales (`klanten/routes.mjs:237`, `server.mjs:597`).
- **Regels:** zonder Notion-sleutel en zonder `crm.postgres` niets (`klanten/routes.mjs:70`); een lezing is 10 minuten geldig, daarna leest de server in de achtergrond opnieuw en geeft tot dan de vorige (`klanten/routes.mjs:35`, `klanten/routes.mjs:68-80`); nog nooit gelezen: hooguit 7000 ms wachten (`klanten/routes.mjs:35`, `klanten/routes.mjs:79`); na een fout pas over een minuut opnieuw, de vorige lezing blijft (`klanten/routes.mjs:73-76`); na een wijziging wordt de lezing gewist en zet een oudere lezing hem niet terug (`klanten/routes.mjs:72-73`, `klanten/routes.mjs:389`, `klanten/routes.mjs:395`, `klanten/routes.mjs:403`, `klanten/routes.mjs:409`); de kansen komen uit de database en hangen aan een profiel via `externe_ref` (`klanten/routes.mjs:58-64`); de koppeling klant en project met een Notion-pagina staat in `externe_ref` (`klanten/routes.mjs:85-88`); alleen geldige, niet weggegooide pagina's met een naam (`klanten/kern.mjs:28`, `klanten/kern.mjs:44-47`); vrije tekst hooguit 2000 tekens (`klanten/kern.mjs:22`); een filter dat `leesCrm` niet kent, gooit een fout (`klanten/crm-db.mjs:25-31`); met `crm.klanttabel` komt de naam altijd uit `klant` (`klanten/crm-db.mjs:41-43`). In het log alleen codes (`klanten/routes.mjs:74`).
- **Gegevens:** leest `crm_pagina`, `klant` (`profiel`, `crm_url`), `klant_contact`, `externe_ref`, `deal` (via `leesKansen`, `salesdb/kansen.mjs`); extern Notion met de leessleutel (`klanten/routes.mjs:2`).
- **Toets:** `klanten/toets.mjs:346` (Notion faalt), `klanten/toets.mjs:502` (PostgreSQL geeft hetzelfde als Notion), `klanten/toets-crm.mjs:68` (vlag uit of aan), `klanten/toets-crm.mjs:96` (één klantrecord).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `notionData`, `laad`, `refs`, `CACHE_MS` | `klanten/routes.mjs:69`, `klanten/routes.mjs:54`, `klanten/routes.mjs:84`, `klanten/routes.mjs:35` |
| `leesCrm`, `uitTabel`, `CRM` | `klanten/crm-db.mjs:51`, `klanten/crm-db.mjs:39`, `klanten/crm-db.mjs:17` |
| `naarKlant` en de andere vormen | `klanten/kern.mjs:43` |
