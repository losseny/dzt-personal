# Verslag en opnames: koppelingen

**Module:** [Verslag en opnames](verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat deze module ervan gebruikt of eraan geeft | Vindplaats |
|---|---|---|
| `notities` | Wispr en stemnotitie maken een gewone notitie; het klantdossier (`notitie-dossier.mjs`) leest die en levert de stappen en `dossier_uitkomst` waar het verslag op wacht; de notitie toont het recap-voorstel en de kaart van een stemnotitie; Nee op de klantkaart haalt een taak weg; het dossier gebruikt `teamlid` uit `verslag/verslag.mjs` en maakt zelf ook projecttaken uit stappen | `wispr/lezer.mjs:7`, `verslag/verslag.mjs:239`, `verslag/verslag.mjs:167-168`, `notities.mjs:118-123`, `notities.mjs:238-239`, `notitie-dossier.mjs:33`, `notitie-dossier.mjs:279-296`, `app.js:2268` |
| `klanten` en `klantportaal` | Het verslag staat als `klant_document` op de klantkaart en in My DZT; tonen, bewerken als webpagina (`klant_document_versie`, migratie 1275) en weghalen gebeuren daar | `verslag/verslag.mjs:9-10`, `verslag/verslag.mjs:159-161`, `migraties/1275-reisbudget-verslag-web.sql:5-6`, `CLAUDE.md:2937-2943` |
| `mail-weging-en-concepten` en `mail-kern` (DZT Mail) | Het recap-voorstel via `maakConcepten` (`mail/concepten.mjs`) en `metTransactie` (`mail/gmail-dienst.mjs`); `mail_drafts` met `voorstel = 'notitie'` | `verslag/verslag.mjs:24-25`, `verslag/verslag.mjs:199-204` |
| `projecten` | De actiepunten worden `projectstap`; `IN_PORTAAL` bepaalt of een project in het portaal staat; de projectmeetings tonen of een notitie uit Wispr komt | `verslag/verslag.mjs:27`, `verslag/verslag.mjs:165-181`, `werk/projectnotitie.mjs:176-177` |
| `uren` | `PRIVE` (de privéregel van de agenda) voor Wispr en de afspraak bij het verslag; `projectUitTitel` voor het project bij een Wispr-meeting | `wispr/lezer.mjs:24`, `wispr/lezer.mjs:134`, `verslag/verslag.mjs:26`, `verslag/verslag.mjs:68`, `uren.mjs:135`, `uren.mjs:217` |
| `prive` (Fit) | `isFitEigenaar` als poort voor de Wispr-login | `wispr/lezer.mjs:25`, `wispr/lezer.mjs:165`, `fit/routes.mjs:17` |
| `werknemers-en-locatie` | `sleutelHash` voor de toestelsleutels van idee en stem | `idee/routes.mjs:19`, `stemnotitie/routes.mjs:12`, `locatie/kern.mjs:58` |
| `facturen` (`factuur_pdf.mjs`) | `maakPdf`, `ASSETS`, `POPPINS` voor het verslag in huisstijl | `verslag/verslag.mjs:23`, `server.mjs:2340`, `verslag/webversie.mjs:9`, `factuur_pdf.mjs:125` |
| `kantoor-motor` | `jsonUit` om het antwoord van het model bij een idee te lezen | `idee/kern.mjs:8` |
| `geheimen-en-koppelingen` | `normaliseer` uit `koppeling.mjs` voor de kandidaten van een stemnotitie; de geheimen (`heeftGeheim`, `leesGeheim`, `zetGeheim`); Drive (`drive.toegang`, `zorgVoorMap`, `upload`) | `stemnotitie/kern.mjs:12`, `wispr/lezer.mjs:23`, `idee/routes.mjs:71-95` |
| `uitrol-en-bewaking` | De scripts `scripts/idee.mjs` en `scripts/stemnotitie.mjs` (sleutels en stand) staan in die module, maar dienen alleen deze module | `scripts/idee.mjs:1`, `scripts/stemnotitie.mjs:1` |
| `achtergrond-en-ai` | `elke` en `SOORT` voor de vijf taken | `achtergrond.mjs:40`, `achtergrond.mjs:46` |
| `server` | `eis`, `audit`, `vlag` uit `hulp.mjs`; de routes vóór de identiteit en de registratie in `server.mjs` | `verslag/verslag.mjs:22`, `wispr/lezer.mjs:22`, `server.mjs:1453-1472` |
| `vandaag-en-dag` | `leesAgenda` uit `agenda.mjs` voor de ontvangers van de recap | `server.mjs:37`, `server.mjs:2340` |
| `command` | Het item Wispr koppelen in Alles; de beschrijving van Notities noemt de Wispr-meetings | `app.js:534`, `app.js:575` |

## Extern

| Dienst | Wat erheen gaat | Wat terugkomt | Vindplaats |
|---|---|---|---|
| Wispr Flow (MCP over HTTP, `api.wisprflow.ai`) | OAuth met een eigen clientregistratie; de tools `search_meetings` (sinds, limiet 50) en `get_meeting` | De lijst meetings en per meeting titel, samenvatting, eigen notities, begin en eind; transcript en deellink worden niet gebruikt | `wispr/lezer.mjs:27`, `wispr/lezer.mjs:51-107`, `wispr/lezer.mjs:121`, `wispr/lezer.mjs:129`, `wispr/lezer.mjs:13` |
| Google Agenda | De dag van de meeting | Afspraken met genodigden, voor de ontvangers van de recap | `verslag/verslag.mjs:217`, `server.mjs:2340` |
| Google Drive | De WAV en de notitie als HTML die Drive een Google Doc maakt, in de map `Ingesproken` | De Drive-id's | `idee/routes.mjs:87-95` |
| Claude (`claude -p`, haiku) | De gemaskeerde stemnotitie met de lijsten van kandidaten | JSON met titel, opgeschoonde tekst, klant, project, zekerheid en het oordeel over schade | `server.mjs:1768`, `stemnotitie/kern.mjs:73-91` |
| Claude (`vraagClaudeStroom`) | Het transcript van een idee | JSON met titel, samenvatting, songtekst, ideeën, to-do's | `server.mjs:2292`, `idee/kern.mjs:118-130` |
| OpenAI Whisper-API (vanaf de laptop, niet de server) | De opname als WAV, met de OpenAI-sleutel van de laptop | Tekst | `stemnotitie/laptop/dzt_stem.py:33`, `stemnotitie/laptop/dzt_stem.py:117-128` |
| Cloudflare Access | Servicetoken van de laptop en de iPhone; het pad `api/stemnotitie` en `api/idee` in een Access-app | Toegang | `stemnotitie/laptop/dzt_stem.py:81-82`, `stemnotitie/laptop/LEESMIJ.md:19-21`, `docs/idee-iphone.md:33-39` |
| Notion | Indirect: de notities uit deze module gaan via de notitiemodule naar Notion als ze niet privé zijn | | `wispr/lezer.mjs:7-8`, `stemnotitie/kern.mjs:5` |

## Claude (MCP)

Deze module biedt geen MCP-tools aan (geen treffer in [inventaris/mcp-tools.md](../../../inventaris/mcp-tools.md) op `wispr`, `verslag`, `stem` of `idee`). Wel is het portaal zelf een MCP-client van Wispr (`wispr/lezer.mjs:19-21`).
