# Marketing en content: koppelingen

**Module:** [Marketing en content](marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

- **Fit en de eigenaar** (`fit/routes.mjs`): beide delen gebruiken `isFitEigenaar` om de eigenaar te herkennen (`marketing/routes.mjs:13`, `content/routes.mjs:17`, `fit/routes.mjs:17`). Welke module `fit/` beschrijft: zie [indeling.md](../../../aanpak/indeling.md).
- **Profiel** (`profiel/routes.mjs`): Marketing gebruikt `fotoSoort` om het type van een beeld te keuren (`marketing/routes.mjs:15`, `profiel/routes.mjs:16-20`).
- **Google Drive** (`drive.mjs`, dezelfde koppeling als de back-up volgens `marketing/routes.mjs:54`): `toegang` en `lijstMetPad` voor de video's (`marketing/routes.mjs:16`, `drive.mjs:63-75`, `drive.mjs:134-146`).
- **Gedeelde hulp** (`hulp.mjs`): `audit`, `eis`, `isId`, `vlag` (`marketing/routes.mjs:14`, `content/routes.mjs:18`).
- **Kantoor** (`kantoor/werkwoord.mjs`): `jsonUit` leest het antwoord van het model bij vertalen (`content/routes.mjs:19`, `content/routes.mjs:201`, `kantoor/werkwoord.mjs:242`). Feedback (`kantoor/feedback.mjs:159`, `kantoor/feedback.mjs:194`) staat open voor de rol `marketing` (`server.mjs:349`).
- **Inbox** (module van de inbox): Marketing schrijft meldingen via `inbox_meld` (`marketing/routes.mjs:50-51`, `migraties/1080-inbox.sql:25`); het scherm laadt `/inbox.js` (`marketing/scherm.js:284`); het portaal linkt een melding met app `marketing` naar `/marketing` (`portaal/portaal.js:213-214`).
- **Sectiedashboard** (`sectie/sectie.mjs`): de tegel Marketing op het dashboard Bedrijf leest `GET /api/marketing` en telt de posts in review (`sectie/sectie.mjs:136`, `sectie/sectie.mjs:146`, `sectie/sectie.mjs:153`).
- **Command** (`app.js`, module `command`): de ingangen Marketing en Content in de lijst van modules (`app.js:542`, `app.js:563`); de knop LinkedIn-posts beoordelen in Achtergrond (`app.js:3296`); accounts met de rol `marketing` maken (`app.js:2857`, `app.js:2932`). De servicewerker van Command (`sw.js`, module `command`) vangt het delen naar de Content Hub af (`sw.js:29-38`).
- **De schil** (`dzt-schil.js`): het menu-item Marketing onder Bedrijf (`dzt-schil.js:674`) en `h`, `vul`, `toast` en `api` voor beide schermen (`marketing/scherm.js:6`, `content/scherm.js:6`); de rol `marketing` valt buiten de team-onderdelen (`dzt-schil.js:661-662`).
- **Server en router** (`server.mjs`): de routes van beide delen (`server.mjs:940`, `server.mjs:987`), de ruwe kant van de Content Hub (`server.mjs:1593`), `/api/ik` (`server.mjs:661`, `server.mjs:668`), het tweede slot van de rol `marketing` (`server.mjs:348-351`, `server.mjs:1560-1564`), de paden op het portaal (`server.mjs:267-268`, `server.mjs:285`), `AGENT_NOOIT` (`server.mjs:392`), de statische bestanden (`server.mjs:1230-1231`, `server.mjs:1235`) en de ronde (`server.mjs:2312-2313`).
- **Offertekit** (`offertekit/assets/`): het witte logo en de lettertypen voor de renders (`content/media.mjs:15-17`).
- **Uitrol en bewaking** (`scripts/`): `scripts/marketing.mjs` start de import (MKT-18); `scripts/proef.mjs:169-175` zet Marketing aan in de proefomgeving met proefaccounts (namen niet overgenomen); `sleutel-openai.mjs` bewaart de OpenAI-sleutel voor de Content Hub (`sleutel-openai.mjs:1`).
- **Accounts en rollen**: de rol `marketing` staat in `ROLLEN` (`server.mjs:324`); lid maken weert de rollen agent, partner, `marketing` en kantoorscherm (`marketing/routes.mjs:191`).

## Extern

| Dienst | Wat erheen gaat | Wat terugkomt | Vindplaats |
|---|---|---|---|
| OpenAI, Whisper-API (`api.openai.com`) | Het geluid van de video als Opus, met een prompt van stopwoorden en vaktermen | Woorden met tijden | `content/media.mjs:49-62` |
| Claude (`vraagClaudeStroom`) | De Nederlandse zinnen van de video in een opdracht | JSON met de Engelse zinnen | `server.mjs:2313`, `content/kern.mjs:177-182`, `content/routes.mjs:201` |
| Notion (alleen lezen) | Leesvragen op drie vaste bronnen en de blokken van elke pagina | Pagina's, eigenschappen, blokken, gesigneerde links naar beelden | `marketing/import.mjs:92-102`, `marketing/import.mjs:116`, `marketing/import.mjs:130`, `marketing/import.mjs:138`, `marketing/import.mjs:170`; client `maakNotion` uit `mail/notion-todo.mjs` (`scripts/marketing.mjs:6`) |
| Google Drive (alleen lezen) | Een lijst van mappen en mp4-bestanden | Naam, pad, grootte, link, datum | `drive.mjs:134-146`, `marketing/routes.mjs:59-61` |
| LinkedIn | Niets vanuit de server; de browser opent de deelpagina in een nieuw tabblad | Niets | `marketing/scherm.js:209` |
| ffmpeg, ffprobe, `bewerk.py` (lokale programma's) | De video en het filter | Het geluid, de duur, de render, de woorden | `content/media.mjs:22-33`, `content/media.mjs:70-77` |

## Claude (MCP)

Geen MCP-tools voor Marketing of de Content Hub gevonden in [inventaris/mcp-tools.md](../../../inventaris/mcp-tools.md). Het agent-account komt niet in Marketing (`marketing/routes.mjs:26`) en niet in de Content Hub (`server.mjs:392`). De vertaling in de Content Hub gebruikt Claude als model in de ronde, niet als MCP (`server.mjs:2313`).
