# Module: Samenwerking

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Deze module is geen scherm voor het team maar de manier waarop aan het portaal wordt gewerkt en hoe het team daarvan hoort. Ze heeft drie delen. Eén: de werkregels voor de twee agents die de repo bouwen (Claude Code en OpenAI Codex) in `AGENTS.md`, `CLAUDE.md` en `docs/`, met de publicatieroute waarlangs Codex na review en goedkeuring zelf frontendbestanden mag samenvoegen (`codex/`, de vlag `codex.publicatie` begint uit). Twee: versies en release notes (`releases/`): wie uitrolt schrijft een note op de opdrachtregel en het team ziet die bij het openen van een app in het venster Wat is er nieuw en onder de inbox. Drie: de bestaande documentatie van v1 zelf, als overzicht van welke sectie en welk document waarover gaat.

## Afbakening en bestanden

Erbij: `AGENTS.md`, `CLAUDE.md` als geheel en als overzicht, de map `docs/` als overzicht, de regels en de twee routes van de publicatieroute (`codex/`), de routes en het schrijven van release notes (`releases/`), de migraties 1199 en 1506.

Niet erbij (zie [koppelingen](koppelingen.md)): het script `scripts/codex.mjs` dat de stappen van de publicatieroute uitvoert en het productieslot (uitrol-en-bewaking); het scherm Feedback in het portaal (home); het inboxpaneel waar het venster Wat is er nieuw in staat (zoeken-en-inbox); de feedbackronde en de voortgang van een melding (kantoor-hulp); de tool `wat_is_nieuw` (uren-mcp); de toetsketen (toetsen-en-poorten); de inhoud van de secties van `CLAUDE.md` en van de documenten in `docs/` over andere modules. Omdat de stappen van de publicatieroute zonder het script niet te beschrijven zijn, staan ze hier als functionaliteit met de vindplaats in `scripts/codex.mjs` en de naam van de module erbij.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `codex/publicatie.mjs` | `FRONTEND`, `alleenFrontend`, `VENSTERS`, `inVenster` en de routefabriek `maakCodexRoutes` met twee routes | 48 |
| `codex/toets.mjs` | Toets van `alleenFrontend` en `inVenster`, zonder database | 13 |
| `releases/releases.mjs` | De routefabriek `maakReleaseRoutes` met twee routes en `nieuweRelease` | 65 |
| `releases/release.mjs` | De opdrachtregel `nieuw` en `lijst` | 30 |
| `releases/toets.mjs` | Toets van release notes en van de voortgang van feedback | 102 |
| `AGENTS.md` | De bindende werkregels voor agents | 125 |
| `CLAUDE.md` | De werkregels per module | 4012 |
| `docs/` | 76 bestanden documentatie | zie [documentatie/docs-overzicht.md](documentatie/docs-overzicht.md) |
| `migraties/1199-releases.sql` | `release`, `release_gezien`, `feedback.uitvoer_op`, rechten | 38 |
| `migraties/terug/1199-releases.sql` | De terugmigratie van 1199 | 5 |
| `migraties/1506-codex-publicatie.sql` | `codex_publicatie`, de vlag `codex.publicatie`, rechten | 25 |
| `scripts/codex.mjs` | De opdrachten `aanvraag`, `review`, `publiceer`, `terug`, `aan`, `uit` en `stand` (module uitrol-en-bewaking) | 106 |
| `server.mjs` | De twee routefabrieken inhangen, de paden per host en rol, `ik.access`, `ZONDER_BON` | 2411 (deel) |
| `portaal/portaal.js` | Het blok Codex wil publiceren in het scherm Feedback | 2827 (deel) |
| `inbox/inbox.js` | Het venster Wat is er nieuw en de versieknop | 431 (deel) |
| `kantoor/feedback-claude.mjs` | De release note bij een opgeloste melding | 116 (deel) |
| `urenmcp/mcp.mjs` | De tool `wat_is_nieuw` | 1555 (deel) |
| `hulp.mjs` | `klantInTekst`, `inKring`, `vlag`, `audit`, `isId` | 87 (deel) |
| `toets.mjs` | De rechten van `codexpublicatie` | 3108 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:103`, `server.mjs:128`, `server.mjs:932` en `server.mjs:1024` (inhangen); `server.mjs:233`, `server.mjs:239`, `server.mjs:250`, `server.mjs:256` en `server.mjs:267` (het pad `releases` per host); `server.mjs:282` (`codexpublicatie` voor de eigenaar op het portaal); `server.mjs:328` (`releases` voor de rol stagiair); `server.mjs:1116` (`/api/releases` zonder bon); `server.mjs:1595` (`ik.access` bij `/api/codexpublicatie`). In `app.js`, `werk/scherm.js` en `dzt-schil.js` staat niets van deze module: zoeken op `codexpublicatie` en `/api/releases` geeft daar niets. De module heeft geen achtergrondtaak: in `codex/` en `releases/` staat geen `elke(...)` en de inventaris van de achtergrondtaken noemt geen van beide.

Gelezen, helemaal: `codex/publicatie.mjs`, `codex/toets.mjs`, `releases/releases.mjs`, `releases/release.mjs`, `releases/toets.mjs`, `AGENTS.md`, `scripts/codex.mjs`, `migraties/1199-releases.sql`, `migraties/terug/1199-releases.sql`, `migraties/1506-codex-publicatie.sql`, `docs/AI_COLLABORATION.md`, `docs/overdracht/README.md`.

Gelezen, deels: `CLAUDE.md` (1-193, alle koppen en de eerste regel van elke sectie, 2719, 3874); `server.mjs` (254-257, 276-283, 309, 312-318, 326-329, 932, 1024, 1116, 1128-1140, 1404, 1590-1597); `portaal/portaal.js` (1575-1600, 2779-2789); `inbox/inbox.js` (330-346, 360-410); `kantoor/feedback-claude.mjs` (1-12, 70-96); `kantoor/feedback.mjs` (146-154); `urenmcp/mcp.mjs` (496-516, 1453-1458); `hulp.mjs` (9-33); `toets.mjs` (248-257); `fit/routes.mjs` (17); `package.json` (16, 18, 103); de 76 bestanden in `docs/` op titel en eerste regels; de koppen van `docs/ARCHITECTURE.md`, `docs/CODEX_ONBOARDING.md`, `docs/FRONTEND_BACKEND_CONTRACT.md` (ook 144-152), `docs/DESIGN_SYSTEM.md`, `docs/handboek/README.md` en `docs/handboek/uitrollen.md` (ook 120-129).

Niet gelezen: de rest van `CLAUDE.md` en van de bestanden in `docs/` (bron voor de andere modules); `productieslot.mjs`, `portaal/toets.mjs`, `urenmcp/toets.mjs` (buiten de afbakening); de plannen buiten de repo waar de code en de documenten naar verwijzen.

## Wie mag wat

De rij rol per recht komt uit de code van de routes. Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar (het recht `cc.eigenaar` en het adres van de eigenaar), niet het agent-account | De aanvragen van Codex lezen | `codex/publicatie.mjs:26`, `codex/publicatie.mjs:30`, `server.mjs:932`, `fit/routes.mjs:17` |
| De eigenaar met een Access-identiteit op hetzelfde verzoek (`ik.access`) | Een gereviewde aanvraag goedkeuren of afwijzen; lokaal 403 | `codex/publicatie.mjs:37-38`, `server.mjs:1595` |
| Ieder ander op `/api/codexpublicatie` | Niets: 404 | `codex/publicatie.mjs:26`, `toets.mjs:255` |
| De host van het portaal | `/api/codexpublicatie` bestaat er alleen via de lijst voor de eigenaar | `server.mjs:281-282`, `server.mjs:309`, `server.mjs:1404` |
| Iedere ingelogde gebruiker behalve het agent-account | De versie die draait lezen | `releases/releases.mjs:15`, `releases/releases.mjs:19-21` |
| De eigen kring (niet de rollen in `BUITEN_KRING`) | De release notes voor het team lezen en Gezien zetten | `releases/releases.mjs:21`, `releases/releases.mjs:33`, `hulp.mjs:13-14` |
| Het adres van de eigenaar | Ook de notes met `voor = eigenaar` | `releases/releases.mjs:16`, `releases/releases.mjs:27` |
| De rol stagiair | `GET` en `POST /api/releases` staan in zijn lijst van routes | `server.mjs:328` |
| Het agent-account | Geen van de vier routes: 404 | `codex/publicatie.mjs:26`, `releases/releases.mjs:15` |
| De groep `portaal` van de team-MCP | De tool `wat_is_nieuw` | `urenmcp/mcp.mjs:507`, `urenmcp/mcp.mjs:1454-1457` |
| Wie op de server een script draait met de eigenaarsrol van de database | Een release note schrijven en tonen; de opdrachten van `scripts/codex.mjs` | `releases/release.mjs:12`, `scripts/codex.mjs:20` |
| Wie `DZT_AGENT=codex` in de omgeving heeft | Geen review en de schakelaar niet zetten | `scripts/codex.mjs:54`, `scripts/codex.mjs:94` |
| De rol van de app in de database | `release` alleen lezen; `release_gezien` en `codex_publicatie` lezen en schrijven | `migraties/1199-releases.sql:33-37`, `migraties/1506-codex-publicatie.sql:22-25` |

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`. De groepen: werkregels en overdracht (SAM-01 tot en met SAM-04), de publicatieroute voor Codex (SAM-05 tot en met SAM-11), versies en release notes (SAM-12 tot en met SAM-17), de bestaande documentatie (SAM-18 tot en met SAM-21).

De vier routes uit de bestanden van de module: `GET /api/codexpublicatie` (SAM-07), `POST /api/codexpublicatie` (SAM-08), `GET /api/releases` (SAM-14), `POST /api/releases` (SAM-15).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| SAM-01 | De werkregels voor agents (`AGENTS.md`) | document; deels afgedwongen in code | [sam-01-de-werkregels-voor-agents.md](functionaliteiten/sam-01-de-werkregels-voor-agents.md) |
| SAM-02 | Wie is eigenaar van welk bestand | alleen documentatie | [sam-02-wie-is-eigenaar-van-welk-bestand.md](functionaliteiten/sam-02-wie-is-eigenaar-van-welk-bestand.md) |
| SAM-03 | Overdracht tussen Codex en Claude (`docs/overdracht/`) | document; vijf notities | [sam-03-overdracht-tussen-codex-en-claude.md](functionaliteiten/sam-03-overdracht-tussen-codex-en-claude.md) |
| SAM-04 | Het contract tussen frontend en backend | document | [sam-04-het-contract-tussen-frontend-en-backend.md](functionaliteiten/sam-04-het-contract-tussen-frontend-en-backend.md) |
| SAM-05 | Een publicatie aanvragen (Codex) | aan (opdrachtregel) | [sam-05-een-publicatie-aanvragen.md](functionaliteiten/sam-05-een-publicatie-aanvragen.md) |
| SAM-06 | Een aanvraag reviewen (Claude) | aan (opdrachtregel) | [sam-06-een-aanvraag-reviewen.md](functionaliteiten/sam-06-een-aanvraag-reviewen.md) |
| SAM-07 | Aanvragen van Codex zien in het portaal | aan | [sam-07-aanvragen-van-codex-zien-in-het-portaal.md](functionaliteiten/sam-07-aanvragen-van-codex-zien-in-het-portaal.md) |
| SAM-08 | Een aanvraag goedkeuren of afwijzen | aan; zonder gevolg zolang de flag uit staat | [sam-08-een-aanvraag-goedkeuren-of-afwijzen.md](functionaliteiten/sam-08-een-aanvraag-goedkeuren-of-afwijzen.md) |
| SAM-09 | Een goedgekeurde aanvraag publiceren (Codex) | achter de flag `codex.publicatie` (false) | [sam-09-een-goedgekeurde-aanvraag-publiceren.md](functionaliteiten/sam-09-een-goedgekeurde-aanvraag-publiceren.md) |
| SAM-10 | Een publicatie terugdraaien | aan (opdrachtregel) | [sam-10-een-publicatie-terugdraaien.md](functionaliteiten/sam-10-een-publicatie-terugdraaien.md) |
| SAM-11 | De schakelaar `codex.publicatie` en de stand | aan (opdrachtregel) | [sam-11-de-schakelaar-en-de-stand.md](functionaliteiten/sam-11-de-schakelaar-en-de-stand.md) |
| SAM-12 | Een release note schrijven | aan (opdrachtregel) | [sam-12-een-release-note-schrijven.md](functionaliteiten/sam-12-een-release-note-schrijven.md) |
| SAM-13 | Release notes op de opdrachtregel tonen | aan (opdrachtregel) | [sam-13-release-notes-op-de-opdrachtregel-tonen.md](functionaliteiten/sam-13-release-notes-op-de-opdrachtregel-tonen.md) |
| SAM-14 | De versie en de release notes lezen | aan | [sam-14-de-versie-en-de-release-notes-lezen.md](functionaliteiten/sam-14-de-versie-en-de-release-notes-lezen.md) |
| SAM-15 | Wat is er nieuw: het venster bij het openen van een app en Gezien | aan | [sam-15-wat-is-er-nieuw-en-gezien.md](functionaliteiten/sam-15-wat-is-er-nieuw-en-gezien.md) |
| SAM-16 | De versie onder de inbox met alle release notes | aan | [sam-16-de-versie-onder-de-inbox.md](functionaliteiten/sam-16-de-versie-onder-de-inbox.md) |
| SAM-17 | Een release note bij een opgeloste feedbackmelding | aan | [sam-17-een-release-note-bij-een-opgeloste-melding.md](functionaliteiten/sam-17-een-release-note-bij-een-opgeloste-melding.md) |
| SAM-18 | `CLAUDE.md`: de werkregels per module | document | [sam-18-claude-md-de-werkregels-per-module.md](functionaliteiten/sam-18-claude-md-de-werkregels-per-module.md) |
| SAM-19 | De documentatie in `docs/` | document; niet geserveerd | [sam-19-de-documentatie-in-docs.md](functionaliteiten/sam-19-de-documentatie-in-docs.md) |
| SAM-20 | Het handboek voor een mens (`docs/handboek/`) | document; eerste versie | [sam-20-het-handboek-voor-een-mens.md](functionaliteiten/sam-20-het-handboek-voor-een-mens.md) |
| SAM-21 | Onboarding, architectuur en design system voor de agents | document | [sam-21-onboarding-architectuur-en-design-system.md](functionaliteiten/sam-21-onboarding-architectuur-en-design-system.md) |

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
| Overzicht van de secties van `CLAUDE.md`, met de module per sectie | [documentatie/claude-md-secties.md](documentatie/claude-md-secties.md) |
| Overzicht van de bestanden in `docs/`, met de module per bestand | [documentatie/docs-overzicht.md](documentatie/docs-overzicht.md) |

Geen bestand voor achtergrondtaken: de module heeft er geen. Geen bestand voor offline en toestellen: de module bewaart niets op het toestel en heeft geen wachtrij (`inbox/inbox.js:365`).

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven toont nog de toewijzing van het moment van schrijven. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/codex.mjs` | `uitrol-en-bewaking` | 5 | 1 |
