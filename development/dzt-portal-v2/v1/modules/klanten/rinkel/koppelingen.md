# Rinkel: koppelingen

**Module:** [Rinkel](rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat deze module ervan gebruikt of wat de ander van deze gebruikt | Vindplaats |
|---|---|---|
| klanten (`klanten/`) | `klantData` = `notionData`: de klanten en contactpersonen met hun telefoonnummer, uit Notion of uit `crm_pagina` met `crm.postgres` | `server.mjs:597`, `server.mjs:1087`, `klanten/routes.mjs:60-81`, `klanten/kern.mjs:49`, `klanten/kern.mjs:62`; `CLAUDE.md:1991-1993` |
| inbox (`inbox/`) | De tabel `inbox` en de functie `inbox_meld`; het scherm toont de soort `beller` als "Aan de lijn" en opent de klant | `migraties/1080-inbox.sql:5-29`, `inbox/inbox.js:16-17`, `inbox/inbox.js:129-134` |
| portaal (`portaal/`) | Het postvak op het portaal toont de soort `beller` als "Belt" | `portaal/portaal.js:449` |
| werk (Service) | Het pad `#klant/<id>` met app `service` opent in `/werk` | `rinkel/routes.mjs:38`, `inbox/inbox.js:16`, `werk/scherm.js:695` |
| locatie (`locatie/`) | `sleutelHash` (SHA-256) | `rinkel/routes.mjs:9`, `locatie/kern.mjs:58` |
| geheimen-en-koppelingen (`koppeling.mjs`) | `NOTION_BRONNEN.klant` als scope in `externe_ref` | `rinkel/routes.mjs:10`, `rinkel/routes.mjs:43`, `koppeling.mjs:18-22` |
| uitrol-en-bewaking (`scripts/`) | `scripts/rinkel.mjs` staat in `scripts/` maar beheert de sleutels van deze module (RNK-07 tot en met RNK-09) | `scripts/rinkel.mjs:1-4`, `package.json:70` |
| (hoofdmap) `server.mjs` | Aanmaken met `db` en `klantData`; de route vóór de identiteit; `lees` | `server.mjs:150`, `server.mjs:1087`, `server.mjs:1445-1452`, `server.mjs:1103` |

## Extern

- **Rinkel (telefooncentrale).** Rinkel stuurt per gebeurtenis een POST met JSON: "incoming call" `{ id, datetime, to, from }` en "call start"
  `{ id, datetime, answeredBy, … }` (`rinkel/routes.mjs:2-5`). Het portaal stuurt alleen `200 { ok: true }` terug (`server.mjs:1449`); het
  roept Rinkel nergens aan (`rinkel/routes.mjs:1-50`). Het adres wordt in Rinkel ingesteld bij beide gebeurtenissen (`scripts/rinkel.mjs:21-22`).
- **Cloudflare.** Het afzenderadres wordt gelezen uit `cf-connecting-ip`; volgens het commentaar komt een verzoek zonder die kop niet via
  Cloudflare (`rinkel/routes.mjs:19`, `rinkel/routes.mjs:23-24`).
- **Notion.** Indirect, via de klantdata van de module klanten (`klanten/routes.mjs:60-62`).

## Claude (MCP)

Geen MCP-tool voor deze module gevonden. Zoeken op `rinkel` (zonder hoofdletters, buiten `node_modules`) gaf alleen `rinkel/`,
`scripts/rinkel.mjs`, `server.mjs`, `package.json`, `bouwpoort.json`, `migraties/1082-rinkel.sql`, `docs/handboek/moduleoverzicht.md` en
drie plekken waar Rinkel als afzender of leverancier voorkomt zonder verband met deze module (`inkoop/pdf.mjs:12`, `mail/acties.mjs:106`,
`inkoop/toets.mjs`, `mail/toets.mjs`).
