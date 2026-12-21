# Module: Geheimen en koppelingen

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Deze module is gereedschap van het platform, geen dagelijks scherm. Zij bestaat uit vier delen: de geheimenstore (`geheimen.mjs`), die geheimen versleuteld als bestand op de server bewaart en teruggeeft; tien sleutelscripts in de hoofdmap (`sleutel-*.mjs`) en `scripts/sleutel-mcp.mjs`, waarmee iemand op de server een sleutel of toestemming vastlegt; de koppeling van klanten en projecten aan pagina's uit Notion (`koppeling.mjs`), met het tabblad Koppelingen onder Instellingen in Command (`#instellingen/koppelingen`); en de functies voor Google Drive (`drive.mjs`), die andere modules gebruiken voor de back-up, kopieën en uploads. Van een geheim staat in dit document alleen de naam van de plek, nooit een waarde.

## Afbakening en bestanden

Erbij: geheimen bewaren, lezen, nagaan en verwijderen; de sleutelscripts, ook `scripts/sleutel-mcp.mjs` (`sleutel:mcp`, `package.json:147`); Notion lezen en klanten en projecten koppelen (automatisch en met de hand); de lijst van kansen onder de route `/api/notiondeals`; de functie die een bron van Notion leest; namen normaliseren; aanmelden bij Google, toegangstokens, mappen, uploads, lijsten en opruimen in Drive.

Niet erbij (zie [koppelingen](koppelingen.md)): de back-up en de herstelproef zelf (uitrol-en-bewaking), de agenda en de koppeling per persoon (vandaag-en-dag), de klantkaart en het lezen uit PostgreSQL met `crm.postgres` (klanten), de kopie van notities naar Notion (notities), de Harvest-import (harvest-en-overstap), de routeberekening (ritten-en-reiskosten), het AMEX-overzicht (bank-en-amex), de documentatiemap en de kopie van projectdocumenten (project-documenten), de Content Hub (marketing-en-content), de schermen van Sales die de kansenlijst gebruiken (offertes), het gebruik van het geheim van `sleutel:mcp` door de herkenning van het agent-account in `server.mjs` en door `mcp-http.mjs` (assistent-en-gesprek) en de overige sleutelscripts in `scripts/` en `agenda.mjs` (`sleutel:mail`, `sleutel:agenda`, `sleutel:agenda-web`; `package.json:39-40`, `package.json:77`).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `geheimen.mjs` | De geheimenstore: bewaren, lezen, bestaan, stempel, verwijderen en een zelftoets | 108 |
| `koppeling.mjs` | Notion lezen, namen normaliseren, de vier routes van de koppeling en een zelftoets | 186 |
| `drive.mjs` | Aanmelden bij Google, toegangstoken, map, upload, lijst, opruimen en ophalen | 210 |
| `sleutel-drive.mjs` | Toestemming voor Drive met `drive.file` | 24 |
| `sleutel-drive-lezen.mjs` | Toestemming voor Drive met `drive.readonly` | 15 |
| `sleutel-drive-amex.mjs` | Toestemming voor Drive met `drive` voor het AMEX-overzicht | 16 |
| `sleutel-drive-docmap.mjs` | Toestemming voor Drive met `drive` voor de documentatiemap | 15 |
| `sleutel-backup.mjs` | De wachtwoordzin van de back-up | 22 |
| `sleutel-harvest.mjs` | Token en account-id van Harvest | 27 |
| `sleutel-notion.mjs` | De leessleutel van Notion | 30 |
| `sleutel-notion-schrijven.mjs` | De schrijfsleutel van Notion voor notities | 24 |
| `sleutel-openai.mjs` | De sleutel van OpenAI | 17 |
| `sleutel-routes.mjs` | De sleutel van Google Routes | 24 |
| `scripts/sleutel-mcp.mjs` | Het geheim van de MCP op afstand (`mcp-agent`) | 14 |
| `server.mjs` | Import van de store en de routes, de aansluiting van `maakKoppelRoutes`, de lijst voor de eigenaar op het portaal, de foutvertaling bij een dubbele sleutel | 2411 (deel) |
| `app.js` | Het tabblad Koppelingen en het oude adres | 10624 (deel) |
| `package.json` | De npm-commando's van de sleutelscripts en de toetsketen | (deel) |
| `migraties/006-koppelingen-en-flags.sql` | `externe_ref`, `externe_bron` (en `feature_flag`) | 36 |
| `toets.mjs` | De blokken over de koppelingen en over Drive | 3108 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:19` (import van `heeftGeheim` en `leesGeheim`), `server.mjs:35` en `server.mjs:975` (`maakKoppelRoutes`), `server.mjs:214-215` (import van `drive.mjs`), `server.mjs:296` (`GET /api/notiondeals` in `PORTAAL_EIGENAAR_ROUTES`), `server.mjs:1648` (409 bij een dubbele sleutel); `app.js:386-388`, `app.js:3030-3058`, `app.js:3130`, `app.js:3177-3180`. De module heeft geen eigen achtergrondtaak, geen vlag van zichzelf, geen MCP-tool en geen plek in het menu van `dzt-schil.js` (zoeken op `koppelingen` in `dzt-schil.js` gaf niets).

Gelezen, helemaal: de dertien bronbestanden hierboven (van `geheimen.mjs` tot en met `sleutel-routes.mjs`), `migraties/006-koppelingen-en-flags.sql` en (21 december 2026) `scripts/sleutel-mcp.mjs`.

Gelezen, deels: `server.mjs` (19, 35, 210-216, 276-309, 368-374, 410-424, 459, 965-978, 1640-1650, 1716-1738, 1880-1893, 1945, 2210-2216 en de regels die zoeken op `Geheim(`, `drive.` en `koppel` oplevert); `app.js` (384-388, 3020-3062, 3120-3135, 3170-3180, 8890-8906 en de regels 8940 en 9082); `toets.mjs` (358-359, 1490-1545); `package.json` (de regels met `sleutel`, `toets` en `backup`); `CLAUDE.md` (60-68, 106-113, 150-156, 172-181, 338-343, 1020-1026, 1988-1994); `docs/oplevering-0b.md` (1-10 en de regels met `koppeling`, `drive` en `sleutel`); `docs/fase-0b-opdracht.md` (39, 70-76); `agenda.mjs` (128-137); `hulp.mjs` (5-20); `mcp-http.mjs` (10, 70-80); `geheimen.mjs` opnieuw op 39-50 en 77 (21 december 2026); `migraties/003-identiteit-en-rechten.sql` (17-22), `migraties/1560-techlead-rechten.sql` (14), `migraties/1216-crm.sql` (5, 21).

Niet gelezen: `klanten/crm-db.mjs` (`crmAan`, `isCrmBron`, `leesCrm`), `backup.mjs`, `herstelproef.mjs`, `agenda.mjs` buiten de genoemde regels, `notion-notities.mjs`, `vertrekadres.mjs`, `amex/amex.mjs`, `docmap/docmap.mjs`, `documenten/routes.mjs`, `sales/schermen.js`, `setup.mjs` en de andere bestanden die de store of Drive gebruiken; zij horen bij andere modules en zijn alleen op hun importregel bekeken.

Niet van toepassing, daarom geen bestand: achtergrondtaken (de module start er geen; de taken van andere modules die Drive of een geheim gebruiken staan in [koppelingen](koppelingen.md)) en offline en toestellen (er staat niets op het toestel).

## Wie mag wat

De rij rol per recht komt uit de migraties. Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `koppeling.beheer` | Notion lezen en koppelen, de stand bekijken, met de hand koppelen en ontkoppelen; het tabblad Koppelingen zien | `koppeling.mjs:88`, `app.js:3130` |
| rol admin | krijgt `koppeling.beheer` | `migraties/003-identiteit-en-rechten.sql:22` |
| rol techlead | krijgt `koppeling.beheer` | `migraties/1560-techlead-rechten.sql:14` |
| `offerte.lezen` | de lijst van kansen opvragen (`GET /api/notiondeals`) | `koppeling.mjs:161` |
| rollen manager, finance en admin | krijgen `offerte.lezen` | `migraties/003-identiteit-en-rechten.sql:17-21` |
| de eigenaar op het portaal | `GET /api/notiondeals` staat in de lijst van routes die op het portaal alleen voor de eigenaar open zijn | `server.mjs:281`, `server.mjs:296`, `server.mjs:309` |
| wie op de server een script draait | een sleutelscript uitvoeren; de store kent zelf geen rechten en hangt aan het Windows-account | `geheimen.mjs:5`, `package.json:30-38`, `package.json:147` |

## Functionaliteiten

De functionaliteiten staan in één map; de groepen zijn: de store (GEH-01 tot en met GEH-04), de koppeling met Notion (GEH-05 tot en met GEH-10), Drive (GEH-11 tot en met GEH-18) en de sleutelscripts (GEH-19 tot en met GEH-29).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| GEH-01 | Een geheim versleuteld bewaren | aan | [geh-01-een-geheim-versleuteld-bewaren.md](functionaliteiten/geh-01-een-geheim-versleuteld-bewaren.md) |
| GEH-02 | Een geheim lezen | aan | [geh-02-een-geheim-lezen.md](functionaliteiten/geh-02-een-geheim-lezen.md) |
| GEH-03 | Nagaan of een geheim bestaat en wanneer het is geschreven | aan | [geh-03-bestaan-en-stempel-van-een-geheim.md](functionaliteiten/geh-03-bestaan-en-stempel-van-een-geheim.md) |
| GEH-04 | Een geheim verwijderen | aan | [geh-04-een-geheim-verwijderen.md](functionaliteiten/geh-04-een-geheim-verwijderen.md) |
| GEH-05 | De bron lezen en automatisch koppelen op unieke naam | aan; de bron hangt af van de vlag `crm.postgres` | [geh-05-bron-lezen-en-automatisch-koppelen.md](functionaliteiten/geh-05-bron-lezen-en-automatisch-koppelen.md) |
| GEH-06 | De stand van de koppelingen bekijken | aan | [geh-06-stand-van-de-koppelingen-bekijken.md](functionaliteiten/geh-06-stand-van-de-koppelingen-bekijken.md) |
| GEH-07 | Met de hand koppelen of ontkoppelen | aan | [geh-07-met-de-hand-koppelen-of-ontkoppelen.md](functionaliteiten/geh-07-met-de-hand-koppelen-of-ontkoppelen.md) |
| GEH-08 | De keuzelijst van kansen voor een offerte | aan | [geh-08-keuzelijst-van-kansen-voor-een-offerte.md](functionaliteiten/geh-08-keuzelijst-van-kansen-voor-een-offerte.md) |
| GEH-09 | Een bron van Notion helemaal lezen | aan; de bron hangt af van de vlag `crm.postgres` | [geh-09-een-bron-van-notion-helemaal-lezen.md](functionaliteiten/geh-09-een-bron-van-notion-helemaal-lezen.md) |
| GEH-10 | Namen normaliseren en unieke paren bepalen | aan | [geh-10-namen-normaliseren-en-unieke-paren.md](functionaliteiten/geh-10-namen-normaliseren-en-unieke-paren.md) |
| GEH-11 | Aanmelden bij Google en de toestemming bewaren | aan | [geh-11-aanmelden-bij-google.md](functionaliteiten/geh-11-aanmelden-bij-google.md) |
| GEH-12 | Een toegangstoken van Google ophalen en onthouden | aan | [geh-12-een-toegangstoken-van-google-ophalen.md](functionaliteiten/geh-12-een-toegangstoken-van-google-ophalen.md) |
| GEH-13 | Een map in Drive zoeken of maken | aan | [geh-13-een-map-in-drive-zoeken-of-maken.md](functionaliteiten/geh-13-een-map-in-drive-zoeken-of-maken.md) |
| GEH-14 | Een bestand naar Drive uploaden | aan | [geh-14-een-bestand-naar-drive-uploaden.md](functionaliteiten/geh-14-een-bestand-naar-drive-uploaden.md) |
| GEH-15 | Bestanden van een soort met hun mappad opvragen | aan | [geh-15-bestanden-van-een-soort-met-hun-mappad.md](functionaliteiten/geh-15-bestanden-van-een-soort-met-hun-mappad.md) |
| GEH-16 | Oude back-ups op Drive naar de prullenbak | aan | [geh-16-back-ups-op-drive-opruimen.md](functionaliteiten/geh-16-back-ups-op-drive-opruimen.md) |
| GEH-17 | Oude codekopieën op Drive naar de prullenbak | aan | [geh-17-codekopieen-op-drive-opruimen.md](functionaliteiten/geh-17-codekopieen-op-drive-opruimen.md) |
| GEH-18 | De nieuwste back-up van Drive halen | aan | [geh-18-de-nieuwste-back-up-van-drive-halen.md](functionaliteiten/geh-18-de-nieuwste-back-up-van-drive-halen.md) |
| GEH-19 | De toestemming voor Drive vastleggen (back-up) | aan | [geh-19-sleutel-drive.md](functionaliteiten/geh-19-sleutel-drive.md) |
| GEH-20 | De toestemming voor Drive lezen vastleggen | aan | [geh-20-sleutel-drive-lezen.md](functionaliteiten/geh-20-sleutel-drive-lezen.md) |
| GEH-21 | De toestemming voor Drive vastleggen (AMEX-overzicht) | aan | [geh-21-sleutel-drive-amex.md](functionaliteiten/geh-21-sleutel-drive-amex.md) |
| GEH-22 | De toestemming voor Drive vastleggen (documentatiemap) | aan | [geh-22-sleutel-drive-docmap.md](functionaliteiten/geh-22-sleutel-drive-docmap.md) |
| GEH-23 | De wachtwoordzin van de back-up vastleggen | aan | [geh-23-sleutel-backup.md](functionaliteiten/geh-23-sleutel-backup.md) |
| GEH-24 | De sleutel van Harvest vastleggen | aan | [geh-24-sleutel-harvest.md](functionaliteiten/geh-24-sleutel-harvest.md) |
| GEH-25 | De leessleutel van Notion vastleggen | aan | [geh-25-sleutel-notion.md](functionaliteiten/geh-25-sleutel-notion.md) |
| GEH-26 | De schrijfsleutel van Notion voor notities vastleggen | aan | [geh-26-sleutel-notion-notities.md](functionaliteiten/geh-26-sleutel-notion-notities.md) |
| GEH-27 | De sleutel van OpenAI vastleggen | aan | [geh-27-sleutel-openai.md](functionaliteiten/geh-27-sleutel-openai.md) |
| GEH-28 | De sleutel van Google Routes vastleggen | aan | [geh-28-sleutel-routes.md](functionaliteiten/geh-28-sleutel-routes.md) |
| GEH-29 | Het geheim van de koppeling op afstand voor Claude maken | aan | [geh-29-sleutel-mcp.md](functionaliteiten/geh-29-sleutel-mcp.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Tabellen, de bestanden van de store en de namen van de geheimen | [gegevens.md](gegevens.md) |
| Wat de module altijd afdwingt of nooit doet, met de audit-acties | [regels-en-grenzen.md](regels-en-grenzen.md) |
| De vlag die meespeelt en de vaste grenzen uit de code | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Andere modules, externe diensten en Claude | [koppelingen.md](koppelingen.md) |
| Besluiten en waarnemingen met bron | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/sleutel-mcp.mjs` | `uitrol-en-bewaking` | 0 | 1 |

Beschreven op 21 december 2026 in GEH-29.
