# Module: Marketing en content

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module heeft twee delen. **Marketing** (`/marketing`) is de contentagenda voor LinkedIn-posts: een bord per status, een agenda op datum, de post zelf met tekst, beeld, review en cijfers, resultaten per post en per pilaar en voor de eigenaar het beheer van pilaren en leden en een lijst van video's in Google Drive. Alleen de eigenaar geeft akkoord; het portaal plaatst zelf niets op LinkedIn. Er is een import uit Notion als commando. **De Content Hub** (`/content`) is alleen voor de eigenaar: een praatvideo uploaden, laten uitschrijven met woordtijden, stiltes, stopwoorden en herpakkers eruit knippen, ondertitels in het Nederlands of Engels en een logo erop zetten; daarna renderen in drie formaten. Het zware werk doet de achtergrondtaak `content`.

## Afbakening en bestanden

Erbij: alles in `marketing/` en `content/`; de rol `marketing` en het tweede slot daarvan; de achtergrondtaak `content`; het commando `scripts/marketing.mjs` dat alleen de import start (het bestand hoort volgens [indeling.md](../../../aanpak/indeling.md) bij `uitrol-en-bewaking`).

Niet erbij (zie [koppelingen](koppelingen.md)): de inbox, het sectiedashboard (`sectie/`), Feedback (`kantoor/feedback.mjs`), de Drive-koppeling (`drive.mjs`), de Notion-client (`mail/notion-todo.mjs`), de servicewerker en de lijst van modules van Command (`sw.js`, `app.js`, module `command`), het menu van de schil (`dzt-schil.js`), het beheer van accounts en de sales- en outboundkant in `CLAUDE.md:806` (Sales en marketing: outbound).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `marketing/kern.mjs` | De regels van Marketing, puur: statussen, velden per status, keuring | 64 |
| `marketing/routes.mjs` | De routes van Marketing, de toegang (`magMarketing`), de meldingen en de video's uit Drive | 199 |
| `marketing/import.mjs` | De import uit Notion | 181 |
| `marketing/scherm.js` | Het scherm van Marketing | 306 |
| `marketing/marketing.html` | De pagina van Marketing met eigen CSS | 58 |
| `marketing/toets.mjs` | Moduletoets van Marketing | 194 |
| `marketing/toets-import.mjs` | Toets van de import | 120 |
| `content/kern.mjs` | De regels van de Content Hub, puur: knipvoorstel, segmenten, ondertitels, ASS, filter, vertaling | 220 |
| `content/media.mjs` | ffmpeg, ffprobe, de Whisper-API en het lokale uitschrijven | 97 |
| `content/routes.mjs` | De routes, de ruwe kant (upload en afspelen) en de ronde | 243 |
| `content/scherm.js` | Het scherm van de Content Hub | 304 |
| `content/content.html` | De pagina van de Content Hub met eigen CSS | 39 |
| `content/content.webmanifest` | Manifest met share target | 21 |
| `content/toets.mjs` | Moduletoets van de Content Hub | 216 |
| `scripts/marketing.mjs` | Het commando voor de import | 26 |
| `migraties/1141-content.sql` | `content_item`, flag `content` | 34 |
| `migraties/1142-content-vertaling.sql` | `vertaling`, `vertaal_status` | 6 |
| `migraties/1160-marketing.sql` | De rol `marketing`, `marketing_lid`, `marketing_pilaar`, `marketing_post`, `marketing_beeld`, inbox-soort `post`, flag `marketing` | 86 |
| `migraties/1163-marketing-notities.sql` | `marketing_post.notities` | 4 |
| `server.mjs` | Imports, `/api/ik`, het tweede slot, de paden op het portaal, `AGENT_NOOIT`, de statische bestanden, de ruwe kant en de ronde | 2411 (deel) |
| `sw.js` | De tak voor delen naar de Content Hub | 132 (deel) |
| `app.js`, `dzt-schil.js`, `sectie/sectie.mjs`, `portaal/portaal.js` | Ingangen naar Marketing en de Content Hub | 10624, 1428, 182, 2827 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:162`, `server.mjs:206`, `server.mjs:210` (imports); `server.mjs:267-268`, `server.mjs:285` (portaal); `server.mjs:324`, `server.mjs:346-351`, `server.mjs:1559-1564` (rol `marketing`); `server.mjs:392` (`AGENT_NOOIT`); `server.mjs:647`, `server.mjs:661`, `server.mjs:668` (`/api/ik`); `server.mjs:940`, `server.mjs:986-987` (routes); `server.mjs:1230-1231`, `server.mjs:1235` (statisch); `server.mjs:1592-1593` (ruwe kant); `server.mjs:1621` (grenzen van het verzoek); `server.mjs:2312-2313` (ronde); `sw.js:29-38`; `app.js:542`, `app.js:563`, `app.js:3296`; `dzt-schil.js:674`; `sectie/sectie.mjs:136-153`; `portaal/portaal.js:213-214`.

Gelezen, helemaal: alle niet-toetsbestanden in `marketing/` en `content/`, `scripts/marketing.mjs`, de vier migraties hierboven. Gelezen, deels: `server.mjs` (regels 260-300, 340-365, 385-395, 640-672, 936-942, 980-995, 1225-1240, 1550-1600, 1615-1625, 2255-2265, 2300-2320 en de regels die zoeken op `marketing` en `content` opleverde); `sw.js` (25-40); `app.js` (528-563, 2857, 2932, 3193, 3292-3297); `dzt-schil.js` (661-676); `sectie/sectie.mjs` (125-156); `portaal/portaal.js` (210-215); `fit/routes.mjs:17`; `profiel/routes.mjs:16-20`; `drive.mjs` (24, 63-75, 134-146); `geheimen.mjs:1`, `geheimen.mjs:18`; `sleutel-openai.mjs:1`; `achtergrond.mjs:40`; `migraties/1080-inbox.sql:25`; de toetsbestanden (de kopregels van de blokken); `CLAUDE.md` (2757-2780 en de regels die zoeken op Marketing, Content Hub, ffmpeg en Whisper opleverde); `docs/handboek/moduleoverzicht.md` (13, 94); `docs/ARCHITECTURE.md` (80-86); `docs/overdracht/2026-12-16-ai-overzicht.md` (1-6, 13).

Niet gelezen: zie [open vragen](open-vragen.md).

## Wie mag wat

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar (`isFitEigenaar`: `cc.eigenaar` en e-mail gelijk aan `EIGENAAR`), niet de agent | Marketing: alles, ook akkoord, aanpassen, gepubliceerd, de inhoud na akkoord, pilaren, leden, video's en elke post weghalen die idee of concept is. De Content Hub: alles, alleen eigen video's | `fit/routes.mjs:17`, `marketing/routes.mjs:32`, `marketing/kern.mjs:24-26`, `marketing/kern.mjs:34`, `marketing/routes.mjs:131`, `content/routes.mjs:38-45` |
| Lid (`marketing_lid`) | Marketing als schrijver: posts maken, schrijven, beeld, status tot en met de review van de eigenaar, plannen na akkoord, cijfers na publicatie, eigen idee of concept weghalen | `marketing/routes.mjs:27-28`, `marketing/kern.mjs:27-28`, `marketing/kern.mjs:33-35` |
| De rol `marketing` | Als lid, maar op elk adres alleen Marketing, `/api/ik` en Feedback; geen inbox | `marketing/routes.mjs:27`, `server.mjs:348-351`, `server.mjs:1560-1564`, `marketing/scherm.js:283-284` |
| Het agent-account | Niets in Marketing of de Content Hub | `marketing/routes.mjs:26`, `content/routes.mjs:39`, `server.mjs:392` |
| De flag `marketing` uit | Marketing bestaat voor niemand | `marketing/routes.mjs:26` |
| De flag `content` uit | De Content Hub bestaat voor niemand; de ronde loopt door | `content/routes.mjs:39`, `content/routes.mjs:196-243` |
| Wie het commando op de server draait | De import uit Notion, met de database-rol `eigenaar` | `scripts/marketing.mjs:13` |

Welke rollen en accounts dit in productie zijn, is `[onbekend]` (zie [open vragen](open-vragen.md)).

## Functionaliteiten

Eén bestand per functionaliteit in `functionaliteiten/`, in twee groepen: `marketing/` (MKT-01 tot en met MKT-19) en `content/` (MKT-20 tot en met MKT-33).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| MKT-01 | Toegang tot Marketing | flag `marketing` (false) | [mkt-01-toegang-tot-marketing.md](functionaliteiten/marketing/mkt-01-toegang-tot-marketing.md) |
| MKT-02 | De rol marketing voor een externe redacteur | flag `marketing` (false) | [mkt-02-de-rol-marketing-voor-een-externe-redacteur.md](functionaliteiten/marketing/mkt-02-de-rol-marketing-voor-een-externe-redacteur.md) |
| MKT-03 | Het bord: posts per status | flag `marketing` (false) | [mkt-03-het-bord-posts-per-status.md](functionaliteiten/marketing/mkt-03-het-bord-posts-per-status.md) |
| MKT-04 | De agenda op datum | flag `marketing` (false) | [mkt-04-de-agenda-op-datum.md](functionaliteiten/marketing/mkt-04-de-agenda-op-datum.md) |
| MKT-05 | Een post maken | flag `marketing` (false) | [mkt-05-een-post-maken.md](functionaliteiten/marketing/mkt-05-een-post-maken.md) |
| MKT-06 | Een post lezen en wijzigen | flag `marketing` (false) | [mkt-06-een-post-lezen-en-wijzigen.md](functionaliteiten/marketing/mkt-06-een-post-lezen-en-wijzigen.md) |
| MKT-07 | De status schuiven als schrijver | flag `marketing` (false) | [mkt-07-de-status-schuiven-als-schrijver.md](functionaliteiten/marketing/mkt-07-de-status-schuiven-als-schrijver.md) |
| MKT-08 | Beoordelen door de eigenaar: akkoord, aanpassen en gepubliceerd | flag `marketing` (false) | [mkt-08-beoordelen-door-de-eigenaar.md](functionaliteiten/marketing/mkt-08-beoordelen-door-de-eigenaar.md) |
| MKT-09 | Melding in de inbox bij review en terugkoppeling | flag `marketing` (false); push niet gebouwd | [mkt-09-melding-in-de-inbox-bij-review-en-terugkoppeling.md](functionaliteiten/marketing/mkt-09-melding-in-de-inbox-bij-review-en-terugkoppeling.md) |
| MKT-10 | Kopieer en open LinkedIn | flag `marketing` (false) | [mkt-10-kopieer-en-open-linkedin.md](functionaliteiten/marketing/mkt-10-kopieer-en-open-linkedin.md) |
| MKT-11 | Beeld bij een post | flag `marketing` (false) | [mkt-11-beeld-bij-een-post.md](functionaliteiten/marketing/mkt-11-beeld-bij-een-post.md) |
| MKT-12 | Cijfers en link na publicatie | flag `marketing` (false) | [mkt-12-cijfers-en-link-na-publicatie.md](functionaliteiten/marketing/mkt-12-cijfers-en-link-na-publicatie.md) |
| MKT-13 | Resultaten per post en per pilaar | flag `marketing` (false) | [mkt-13-resultaten-per-post-en-per-pilaar.md](functionaliteiten/marketing/mkt-13-resultaten-per-post-en-per-pilaar.md) |
| MKT-14 | Een post weghalen | flag `marketing` (false) | [mkt-14-een-post-weghalen.md](functionaliteiten/marketing/mkt-14-een-post-weghalen.md) |
| MKT-15 | Pilaren beheren | flag `marketing` (false) | [mkt-15-pilaren-beheren.md](functionaliteiten/marketing/mkt-15-pilaren-beheren.md) |
| MKT-16 | Leden beheren | flag `marketing` (false) | [mkt-16-leden-beheren.md](functionaliteiten/marketing/mkt-16-leden-beheren.md) |
| MKT-17 | Video's uit Google Drive | flag `marketing` (false); vraagt de Drive-koppeling | [mkt-17-videos-uit-google-drive.md](functionaliteiten/marketing/mkt-17-videos-uit-google-drive.md) |
| MKT-18 | Import uit Notion | aan als commando, nooit in een ronde | [mkt-18-import-uit-notion.md](functionaliteiten/marketing/mkt-18-import-uit-notion.md) |
| MKT-19 | De schil van Marketing en de ingangen elders | flag `marketing` (false) | [mkt-19-de-schil-van-marketing-en-ingangen-elders.md](functionaliteiten/marketing/mkt-19-de-schil-van-marketing-en-ingangen-elders.md) |
| MKT-20 | Toegang tot de Content Hub | flag `content` (true) | [mkt-20-toegang-tot-de-content-hub.md](functionaliteiten/content/mkt-20-toegang-tot-de-content-hub.md) |
| MKT-21 | De lijst van video's | flag `content` (true) | [mkt-21-de-lijst-van-videos.md](functionaliteiten/content/mkt-21-de-lijst-van-videos.md) |
| MKT-22 | Een video uploaden in delen | flag `content` (true) | [mkt-22-een-video-uploaden-in-delen.md](functionaliteiten/content/mkt-22-een-video-uploaden-in-delen.md) |
| MKT-23 | Delen vanaf de telefoon | flag `content` (true) | [mkt-23-delen-vanaf-de-telefoon.md](functionaliteiten/content/mkt-23-delen-vanaf-de-telefoon.md) |
| MKT-24 | Uitschrijven met woordtijden | aan in de ronde; vraagt een OpenAI-sleutel of het lokale gereedschap | [mkt-24-uitschrijven-met-woordtijden.md](functionaliteiten/content/mkt-24-uitschrijven-met-woordtijden.md) |
| MKT-25 | Het knipvoorstel | aan in de ronde | [mkt-25-het-knipvoorstel.md](functionaliteiten/content/mkt-25-het-knipvoorstel.md) |
| MKT-26 | De editor: knippen en woorden verbeteren | flag `content` (true) | [mkt-26-de-editor-knippen-en-woorden-verbeteren.md](functionaliteiten/content/mkt-26-de-editor-knippen-en-woorden-verbeteren.md) |
| MKT-27 | Engelse ondertitels | flag `content` (true); op een klik | [mkt-27-engelse-ondertitels.md](functionaliteiten/content/mkt-27-engelse-ondertitels.md) |
| MKT-28 | Renderen in formaten en talen | flag `content` (true); vraagt ffmpeg | [mkt-28-renderen-in-formaten-en-talen.md](functionaliteiten/content/mkt-28-renderen-in-formaten-en-talen.md) |
| MKT-29 | Video en renders afspelen en downloaden | flag `content` (true) | [mkt-29-video-en-renders-afspelen-en-downloaden.md](functionaliteiten/content/mkt-29-video-en-renders-afspelen-en-downloaden.md) |
| MKT-30 | Het origineel opruimen | flag `content` (true) | [mkt-30-het-origineel-opruimen.md](functionaliteiten/content/mkt-30-het-origineel-opruimen.md) |
| MKT-31 | Opnieuw na een fout | flag `content` (true) | [mkt-31-opnieuw-na-een-fout.md](functionaliteiten/content/mkt-31-opnieuw-na-een-fout.md) |
| MKT-32 | Een video verwijderen | flag `content` (true) | [mkt-32-een-video-verwijderen.md](functionaliteiten/content/mkt-32-een-video-verwijderen.md) |
| MKT-33 | De ronde content | aan zonder `UREN_PG`; kijkt niet naar de flag | [mkt-33-de-ronde-content.md](functionaliteiten/content/mkt-33-de-ronde-content.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Offline en toestellen | [offline-en-toestellen.md](offline-en-toestellen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven toont nog de toewijzing van het moment van schrijven. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/marketing.mjs` | `uitrol-en-bewaking` | 1 | 1 |
