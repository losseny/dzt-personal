# Notion-archief: koppelingen

**Module:** [Notion-archief](notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat deze module van andere modules gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| `learning` | `blokkenNaarTekst` zet de blokken om naar tekst | `notion-archief/archiveer.mjs:14`, `learning/kennis.mjs:45` |
| `server` | `openDb` en de rol eigenaar; `migreer` en `terugMigratie` in de toets | `notion-archief/archiveer.mjs:155`, `notion-archief/toets.mjs:7`, `db.mjs:16`, `db.mjs:68` |
| `geheimen-en-koppelingen` | `leesGeheim('notion-cc')`; dezelfde sleutelnaam staat als `SLEUTEL_CC` in `notion-notities.mjs:20` (module `notities`) | `notion-archief/archiveer.mjs:156`, `notion-archief/archiveer.mjs:160` |
| `toetsen-en-poorten` | `toetsDatabase` voor de toets; de toets staat in de keten; de bouwpoort telt de vaste datums | `notion-archief/toets.mjs:4`, `package.json:18`, `bouwpoort.json:60` |
| `uitrol-en-bewaking` | De back-up dumpt de database als `dzt_uren_eigenaar` en sluit alleen de tabeldata van `public.locatie_aanwezig` en drie privéschema's uit; het archief gaat dus mee | `backup.mjs:28`, `backup.mjs:123`, `backup.mjs:136-137` |

## Wat andere modules van deze module gebruiken

Alle imports lezen `notion_archief` met de eigenaarsrol; geen enkele schrijft erin, behalve toetsen die zelf rijen zetten.

| Module | Wat | Vindplaats |
|---|---|---|
| `regels-en-ketens` | De import van ketens en stappen uit de rijen van één database (`--overstap`) | `ketens/ketens-db.mjs:7`, `ketens/ketens-db.mjs:64-66`; toets `ketens/toets-db.mjs:28` |
| `klanten` | De import van klanten, partners en contactpersonen (`--overstap`) | `klanten/crm-db.mjs:7-8`, `klanten/crm-db.mjs:60`, `klanten/crm-db.mjs:67`; `migraties/1216-crm.sql:6`; toets `klanten/toets-crm.mjs:45`, `klanten/toets-crm.mjs:66` |
| `bedrijf` | De import van bedrijfsgegevens uit vaste archiefpagina's (id's in de code, 20 november 2026) | `bedrijf/bedrijf.mjs:4`, `bedrijf/bedrijf.mjs:10`, `bedrijf/bedrijf.mjs:57-62`; toets `bedrijf/toets.mjs:8`, `bedrijf/toets.mjs:58-73` |
| `prive` (Strategie) | De import van Strategie; het script staat in `scripts/` (module `uitrol-en-bewaking`). Inhoud niet beschreven | `scripts/strategie.mjs:1`, `scripts/strategie.mjs:23`, `scripts/strategie.mjs:33`, `strategie/kern.mjs:4`, `migraties/1297-strategie.sql:6`; toets `strategie/toets.mjs:63-71` |
| `offertes` | De migratie van de productdatabase leest de velden `Categorie` en `Prijsregel` uit het archief bij de producten | `migraties/1586-productdatabase.sql:99` |

De volgorde bij een overstap staat in `CLAUDE.md`: eerst het archief verversen, dan de import (`CLAUDE.md:1978`, `CLAUDE.md:1998`;
ook `ketens/ketens-db.mjs:7`, `klanten/crm-db.mjs:7`). De code dwingt die volgorde niet af `[gecontroleerd]` (de imports lezen wat er
staat, `ketens/ketens-db.mjs:66`, `klanten/crm-db.mjs:67`).

Geen scherm van een andere module toont het archief: zoeken op `notion_archief` in `server.mjs`, `app.js`, `werk/scherm.js` en
`dzt-schil.js` levert niets op.

## Extern

| Dienst | Wat erheen gaat | Wat terugkomt | Vindplaats |
|---|---|---|---|
| Notion-API (`api.notion.com`) | Zoekvraag, vraag om blokken, opmerkingen en een pagina, met de sleutel als `Bearer` | De zoeklijst, blokken, opmerkingen, de pagina | `notion-archief/archiveer.mjs:26-27`, `notion-archief/archiveer.mjs:43`, `notion-archief/archiveer.mjs:78`, `notion-archief/archiveer.mjs:99`, `notion-archief/archiveer.mjs:136` |
| De opslag van Notion-bestanden (de `file`-link) | Een `GET` op de link, zonder sleutel | De bytes en het type | `notion-archief/archiveer.mjs:85-91` |

Een extern bestand (link buiten Notion) wordt niet opgehaald (`notion-archief/archiveer.mjs:138`).

## Claude (MCP)

Geen MCP-tools: er is geen tool die het archief leest of de ronde start (`inventaris/mcp-tools.md` noemt het archief niet; zoeken op
`notion_archief` in de repo geeft geen treffer in de MCP-bestanden). `[gecontroleerd]`
