# Module: Bedrijf

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Het bedrijfsoverzicht is een pagina om de gegevens van het eigen bedrijf op te zoeken, elk gegeven met zijn bron. Registratie, adres,
contact en bank komen live uit de instelling `bedrijf` die in Beheer wordt gezet; de rest komt uit een eenmalige import uit het
Notion-archief in de tabel `bedrijf_gegeven` (`bedrijf/bedrijf.mjs:1-6`). De pagina staat als tab Bedrijf op `/sales`
(`sales/sales.js:88-101`, `sales/sales.js:155`) en in het menu onder de groep Bedrijf (`dzt-schil.js:673`). Alleen de eigenaar ziet
hem; ieder ander krijgt 404 (`bedrijf/bedrijf.mjs:92`). De module leest alleen; wijzigen gebeurt in Beheer. Een regel, geen AI
(`bedrijf/bedrijf.mjs:2`).

## Afbakening en bestanden

Erbij: de route `GET /api/bedrijf`; het samenvoegen van Beheer en archief per rubriek; de import uit `notion_archief` met het
uitlezen van de archiefpagina's; de lijst van wat nog niet is vastgelegd; het scherm `toonBedrijf` in Sales; de toegang tot de route
op het portaal.

Niet erbij (zie [koppelingen](koppelingen.md)): het zetten van de bedrijfsgegevens in Beheer (`GET` en `PUT /api/instellingen`,
module facturen); het Notion-archief zelf (module notion-archief); de pagina `/sales` met haar andere tabs (module offertes); het menu
(module schil); de sectie Bedrijf op Home en de kaart in het portaal (module home).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `bedrijf/bedrijf.mjs` | De bronnen, het uitlezen van het archief (`uitArchief`), de import (`importeer`), de vorm van Beheer (`uitBeheer`), de rubrieken, de route en de opdrachtregel | 105 |
| `bedrijf/toets.mjs` | De moduletoets | 104 |
| `migraties/1250-bedrijfsgegevens.sql` | De tabel `bedrijf_gegeven` en de rechten van de app erop | 22 |
| `migraties/terug/1250-bedrijfsgegevens.sql` | De tabel weer weg | 2 |
| `sales/sales.js` | Het scherm `toonBedrijf`, de tab en het scherm in `SCHERMEN` | 185 (deel) |
| `sales/sales.css` | De opmaak van een rij | 262 (deel) |
| `server.mjs` | De import van `maakBedrijfRoutes`, het opnemen van de routes, de toegang op het portaal | 2411 (deel) |
| `dzt-schil.js` | Het menu-item en de herkenning van het actieve item | 1428 (deel) |
| `sectie/sectie.mjs` | De tegel in de sectie Bedrijf | 182 (deel) |
| `portaal/portaal.js` | De kaart Bedrijfsgegevens | 2827 (deel) |
| `package.json` | Het script `toets:bedrijf` en de keten | 200 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:158` (import), `server.mjs:943` (routes opgenomen),
`server.mjs:280` en `server.mjs:301` (toegang op het portaal); `sales/sales.js:88-101`, `sales/sales.js:148`, `sales/sales.js:155`
(scherm en tab); `sales/sales.css:168-172`; `dzt-schil.js:673`, `dzt-schil.js:695` (menu); `sectie/sectie.mjs:152` (tegel);
`portaal/portaal.js:1935` (kaart). Geen achtergrondtaak, geen MCP-tool.

Gelezen, helemaal: `bedrijf/bedrijf.mjs`, `bedrijf/toets.mjs`, `migraties/1250-bedrijfsgegevens.sql`,
`migraties/terug/1250-bedrijfsgegevens.sql`. Gelezen, deels: `sales/sales.js` (80-160); `sales/sales.css` (168-172); `server.mjs`
(158, 270-312, 316, 669-672, 938-946, 1241); `dzt-schil.js` (664-673, 693-697); `sectie/sectie.mjs` (14, 37, 46-47, 120-160);
`sectie/toets.mjs` (80-90); `portaal/portaal.js` (1925-1940); `facturen.mjs` (662-686); `hulp.mjs` (5, 11);
`migraties/1211-notion-archief.sql` (op `CREATE`, kolommen en rechten); `migraties/011-facturen.sql` (16-20); `package.json` (16, 18,
62); `CLAUDE.md` (3249-3262); `docs/handboek/moduleoverzicht.md` (96). Niet gelezen: `notion-archief/archiveer.mjs` (maakt de
archiefpagina's, module notion-archief); de rest van `sales/sales.js` en `server.mjs` (andere modules).

## Wie mag wat

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar (recht `cc.eigenaar`, e-mail gelijk aan `EIGENAAR`, geen agent) | Het overzicht lezen, in Command en op het portaal | `bedrijf/bedrijf.mjs:92`, `server.mjs:316` (adres niet overgenomen), `server.mjs:301` |
| Ieder ander, ook admin en finance | Niets: de route geeft 404 `onbekend` | `bedrijf/bedrijf.mjs:92`; toets `bedrijf/toets.mjs:92-96` |
| Het agent-account (`ik.agent`) | Niets, ook als het de eigenaar is | `bedrijf/bedrijf.mjs:92` |
| Wie de import draait | Met de databaserol `eigenaar`: `notion_archief` lezen, `bedrijf_gegeven` wissen en vullen | `bedrijf/bedrijf.mjs:57`, `bedrijf/bedrijf.mjs:101-104` |
| De databaserol van de app (`dzt_uren`) | Alleen `SELECT` op `bedrijf_gegeven`; geen toegang tot `notion_archief` | `migraties/1250-bedrijfsgegevens.sql:18-22`, `migraties/1211-notion-archief.sql:41-42`; toets `bedrijf/toets.mjs:71-73` |
| Wie het menu-item ziet | Wie in `/api/ik` de waarde `command` krijgt | `dzt-schil.js:673`, `server.mjs:669` |

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| BDR-01 | Het bedrijfsoverzicht ophalen | aan | [bdr-01-het-bedrijfsoverzicht-ophalen.md](functionaliteiten/bdr-01-het-bedrijfsoverzicht-ophalen.md) |
| BDR-02 | Alleen de eigenaar, ook op het portaal | aan | [bdr-02-alleen-de-eigenaar-ook-op-het-portaal.md](functionaliteiten/bdr-02-alleen-de-eigenaar-ook-op-het-portaal.md) |
| BDR-03 | Gegevens uit Beheer live tonen | aan | [bdr-03-gegevens-uit-beheer-live-tonen.md](functionaliteiten/bdr-03-gegevens-uit-beheer-live-tonen.md) |
| BDR-04 | De import uit het Notion-archief draaien | aan; opdrachtregel | [bdr-04-de-import-uit-het-notion-archief-draaien.md](functionaliteiten/bdr-04-de-import-uit-het-notion-archief-draaien.md) |
| BDR-05 | Registratie, vorig adres en contactpersoon uit het bedrijfsprofiel | aan | [bdr-05-registratie-vorig-adres-en-contactpersoon-uit-het-profiel.md](functionaliteiten/bdr-05-registratie-vorig-adres-en-contactpersoon-uit-het-profiel.md) |
| BDR-06 | De contracttabel uit het bedrijfsprofiel | aan | [bdr-06-de-contracttabel-uit-het-profiel.md](functionaliteiten/bdr-06-de-contracttabel-uit-het-profiel.md) |
| BDR-07 | Leveranciers en adviseurs uit het archief | aan | [bdr-07-leveranciers-en-adviseurs-uit-het-archief.md](functionaliteiten/bdr-07-leveranciers-en-adviseurs-uit-het-archief.md) |
| BDR-08 | Website, trainingspartner en reiskostenregeling | aan | [bdr-08-website-trainingspartner-en-reiskostenregeling.md](functionaliteiten/bdr-08-website-trainingspartner-en-reiskostenregeling.md) |
| BDR-09 | Wat nog niet is vastgelegd | aan | [bdr-09-wat-nog-niet-is-vastgelegd.md](functionaliteiten/bdr-09-wat-nog-niet-is-vastgelegd.md) |
| BDR-10 | Het scherm Bedrijf in Sales | aan | [bdr-10-het-scherm-bedrijf-in-sales.md](functionaliteiten/bdr-10-het-scherm-bedrijf-in-sales.md) |
| BDR-11 | De ingangen: menu, sectietegel en kaart | aan | [bdr-11-de-ingangen-menu-sectietegel-en-kaart.md](functionaliteiten/bdr-11-de-ingangen-menu-sectietegel-en-kaart.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

Geen bestand voor achtergrondtaken: de module heeft geen taak met `elke(...)`; de import draait alleen met de hand
(`bedrijf/bedrijf.mjs:101-105`). Geen bestand voor offline en toestellen: het scherm bewaart niets op het toestel
(`sales/sales.js:90-101`).

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.
