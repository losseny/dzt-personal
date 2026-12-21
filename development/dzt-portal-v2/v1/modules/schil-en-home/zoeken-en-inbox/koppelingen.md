# Zoeken en inbox: koppelingen

**Module:** [Zoeken en inbox](zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De namen van de modules komen uit `aanpak/indeling.md`. Van de code van andere modules is alleen de genoemde regel gelezen, tenzij anders vermeld.

## Wat deze module van andere modules gebruikt

| Wat | Van welke module | Vindplaats |
|---|---|---|
| `eis`, `mag`, `vlag`, `isId`, `isDatum`, `audit`, `inKring` | server (`hulp.mjs`) | `zoek/zoek.mjs:25`, `inbox/routes.mjs:5`, `eigentodo/routes.mjs:7` |
| De mutatielaag: transactie, `dzt.ik`, `Idempotency-Key`, de bon | server (`server.mjs`) | `server.mjs:1134-1170` |
| De sloten per host en rol waar `zoek`, `inbox` en `eigentodo` in staan | server (`server.mjs`) | `server.mjs:233`, `239`, `250`, `256`, `267`, `327-328` |
| `elke(...)` en de soort van de taak | achtergrond-en-ai (`achtergrond.mjs`) | `server.mjs:2219`, `achtergrond.mjs:47` |
| `WERK_VLAG`, `DICHT_SQL` | de modules onder `werk/` (service, projecten) | `zoek/zoek.mjs:27`, `zoek/zoek.mjs:29`, `eigentodo/routes.mjs:8` |
| `KENNIS_VLAG`, `KENNIS_LINK` | learning | `zoek/zoek.mjs:28`, `zoek/zoek.mjs:33` |
| `magZichtSql` (vertrouwelijke rapporten) | klanten (`klanten/documenten.mjs`) | `zoek/zoek.mjs:26`, `zoek/zoek.mjs:164` |
| De tabellen van klanten, projecten, werk, notities, het dossier, offertes, facturen, mail, de kennisbank en klantdocumenten | de modules van die tabellen | `zoek/zoek.mjs:79-165`; zie [gegevens](gegevens.md) |
| `h`, `dztApi`, `toast`, `dztDatum` en het chat-icoon | schil (`dzt-schil.js`) | `inbox/inbox.js:20`, `dzt-schil.js:54`, `dzt-schil.js:82`, `dzt-schil.js:164`, `dzt-schil.js:473`, `dzt-schil.js:997` |
| `$`, `h`, `vul`, `api`, `opTelefoon`, `NIET_LOKAAL` | command (`app.js`) | `zoek/scherm.js:1-2`, `zoek/scherm.js:6`, `app.js:5088` |
| De stijl van het belletje en het venster | schil (`dzt-app.css`) | `dzt-app.css:425-428`, `dzt-app.css:490-494` |
| `POST /api/projectstappen/:id/opmerkingen`, `POST /api/werk/:id/opmerking`, `GET` en `PUT /api/werk/:id` (Reageer en op naam zetten) | de modules onder `werk/` | `inbox/inbox.js:185`, `inbox/inbox.js:205`, `inbox/inbox.js:217-218` |
| `GET /api/marketing/:id`, `POST /api/marketing/:id/status` (Akkoord) | marketing-en-content | `inbox/inbox.js:236-238` |
| `GET /api/chat` | chat-en-teambord | `inbox/inbox.js:96` |
| `GET /api/ik` | server | `inbox/inbox.js:99` |
| `GET /api/v1/mailboxes`, `GET /api/v1/inbox` (de bak Gevraagd aan mij) | mail-kern | `inbox/inbox.js:101-103` |
| `GET` en `POST /api/releases` | samenwerking (`releases/`) | `inbox/inbox.js:373`, `inbox/inbox.js:405`, `releases/releases.mjs:18`, `releases/releases.mjs:31` |
| `GET /api/werkprojecten` (de keuzelijst bij een todo naar een project) | de modules onder `werk/` | `portaal/portaal.js:980` |

## Wat andere modules van deze module gebruiken

### Zoeken

| Wie | Wat | Vindplaats |
|---|---|---|
| schil | Het zoekvenster van het portaal roept `GET /api/zoek` aan met `team=1`; het voegt Vraag DZT en + Ticket maken toe. Beschreven bij de module schil (SCH-24 tot en met SCH-27) | `dzt-schil.js:1075-1283`, `dzt-schil.js:1229` |
| werk-scherm | Het zoekveld van Service roept `GET /api/zoek` aan met `team=1` | `werk/scherm.js:641-659` |
| home | De zoekknop op Home opent het zoekvenster van de schil | `portaal/portaal.js:787-789` |
| uren-mcp | De groep `zoeken` roept `GET /api/zoek` aan met `team=1`; gebruikt `MODULES` voor de keuze van een module | `urenmcp/mcp.mjs:55`, `urenmcp/mcp.mjs:465-471` |
| assistent-en-gesprek (`vraagdzt/`) | Vraag DZT gebruikt `zoek` en `rechten` rechtstreeks, met de teamstand | `vraagdzt/vraag.mjs:16`, `vraagdzt/vraag.mjs:118`, `vraagdzt/vraag.mjs:122` |
| mail-kern | Het zoeken in de maillijst gebruikt `DOC.mail_threads` en `DOC.mail_messages` en dus dezelfde indexen | `mail/routes.mjs:44`, `mail/routes.mjs:140-143` |
| service (`werk/support.mjs`) | Gebruikt `DOC.kennis_item` voor het vinden van kennisartikelen | `werk/support.mjs:24`, `werk/support.mjs:385-387` |

### Inbox: wie er meldingen in zet

Deze schrijvers horen bij andere modules. Zij gebruiken `inbox_meld`, tenzij er "rechtstreeks" staat.

| Wie | Soort | Vindplaats |
|---|---|---|
| chat-en-teambord | `chat`, `genoemd`: een trigger op `chat_bericht` en een melding vanuit de route; de route zet meldingen van een gesprek ook op gelezen | `migraties/1081-chat.sql:30-42`, `migraties/1207-chat-noemen.sql:6`, `chat/routes.mjs:223`, `chat/routes.mjs:264-265` |
| rinkel | `beller` | `migraties/1082-rinkel.sql:17-18`, `rinkel/routes.mjs:37`; een script telt deze regels (`scripts/rinkel.mjs:30`) |
| service (`werk/`) | `taak` bij een nieuw ticket in Triage (trigger `werkitem_triage_inbox`) | `migraties/1218-triage-bel.sql:5-15`, `migraties/1219-triage-bel-dennie.sql:3`, `migraties/1455-triage-bel-zonder-dennie.sql:4`, `migraties/1456-triage-filter.sql:9` |
| service (`werk/escalatie.mjs`) | `escalatie` en `taak`; leest de tabel om dubbele meldingen per dag te voorkomen | `werk/escalatie.mjs:136-138`, `werk/escalatie.mjs:159`, `werk/escalatie.mjs:191-199` |
| service (`werk/overleg.mjs`) | `update` | `werk/overleg.mjs:124`, `werk/overleg.mjs:175`, `werk/overleg.mjs:216` |
| service (`werk/stagepool.mjs`) | `taak` | `werk/stagepool.mjs:59` |
| projecten (`werk/projecten.mjs`) | `taak` | `werk/projecten.mjs:221` |
| klantportaal | `opmerking` | `klantportaal/routes.mjs:585` |
| kantoor-hulp of kantoor-motor (`kantoor/feedback.mjs`, `kantoor/feedback-claude.mjs`) | `feedback` | `kantoor/feedback.mjs:127`, `kantoor/feedback-claude.mjs:64`, `migraties/1161-feedback-inbox.sql:5-6` |
| marketing-en-content | `post` | `marketing/routes.mjs:50`, `migraties/1160-marketing.sql:71-74` |
| project-uitvoering (`ontvangst/`) | `ontvangst` | `ontvangst/ontvangst.mjs:129` |
| project-uitvoering (`licentie/`) | `licentie`, rechtstreeks | `licentie/licentie.mjs:293`, `licentie/licentie.mjs:473` |
| verlof | `verlof`, rechtstreeks | `verlof/routes.mjs:167` |
| werknemers-en-locatie | `werknemer`, rechtstreeks | `werknemers/routes.mjs:118` |
| beveiliging | `beveiliging` | `beveiliging/melding.mjs:48-50` |
| kansen (`webaanvraag/`) | `aanvraag`; zet de eigen meldingen ook op gelezen | `webaanvraag/aanvraag.mjs:93-94`, `webaanvraag/aanvraag.mjs:112-114` |

### Inbox: wie de tabel of de haken leest

| Wie | Wat | Vindplaats |
|---|---|---|
| service (`werk/push.mjs`) | De ronde voor push leest meldingen van de soort `taak` en de app `service` uit `inbox` en ontleedt de sleutel | `werk/push.mjs:27-31` |
| de modules onder `werk/` | Gebruiken `inbox_genoemd` om te tonen wie er gemeld is | `werk/routes.mjs:614`, `werk/projecten.mjs:1011` |
| home | Leest `GET /api/inbox` voor het Postvak en Nieuw op je naam; gebruikt `dztInbox` en `dztInboxKop` | `portaal/portaal.js:262`, `portaal/portaal.js:402-406`, `portaal/portaal.js:448-454` |
| schil | Het chat-icoon opent het venster met `dztGesprekken` en leest `dztGesprekTeller` | `dzt-schil.js:998`, `dzt-schil.js:1001` |
| Elke schil die `/inbox.js` laadt | Het belletje | zie [ZOE-21](functionaliteiten/inbox/zoe-21-het-belletje-met-teller.md) |

### Eigen todo's

| Wie | Wat | Vindplaats |
|---|---|---|
| home | Het paneel Mijn todo's staat in `portaal/portaal.js` | `portaal/portaal.js:970-1016` |
| projecten | Een todo wordt een rij in `projectstap`; de trigger `projectstap_inbox` loopt mee | `eigentodo/routes.mjs:64-66` |

## Extern

De module roept geen externe dienst aan. Wel:

- Links in de zoekresultaten wijzen naar de hosts van Projecten en Service en naar het portaal (`zoek/zoek.mjs:31-32`, `learning/link.mjs:3`).
- Het belletje stuurt de browser naar de hosts van de modules (`inbox/inbox.js:14-15`, `inbox/inbox.js:109`).
- Het programma DZT Werkvelden leest de titel van een verborgen portaalvenster ([ZOE-29](functionaliteiten/inbox/zoe-29-aantallen-in-de-titel-voor-werkvelden.md)). Werkvelden zelf staat niet in deze repo, voor zover in de bronnen van deze module te zien `[onbekend]`.

## Claude (MCP)

De module heeft zelf geen MCP-tool. De tool `dzt_zoeken` van de module uren-mcp gebruikt de route van zoeken, altijd met `team=1`, achter de flag `mcp.zoeken` (beginwaarde uit) (`urenmcp/mcp.mjs:70`, `urenmcp/mcp.mjs:465-471`, `urenmcp/mcp.mjs:1420-1425`, `migraties/1342-mcp-groepen-team.sql:6`). De inbox en de eigen todo's hebben geen tool; `inbox/routes.mjs:8` en `eigentodo/routes.mjs:22` weigeren de agent.
