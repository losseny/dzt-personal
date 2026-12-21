# Beveiliging: koppelingen

**Module:** [Beveiliging](beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

Wat deze module van een andere gebruikt:

- **Werk** (`werk/`): `maakTicket` voor het ticket per update (`beveiliging/bot.mjs:15`, `beveiliging/bot.mjs:179`, `werk/routes.mjs:94`); `CARE_SQL` voor het contract (`beveiliging/bot.mjs:13`, `werk/kern.mjs:17`); `dienstNu` voor de support van de week (`beveiliging/bot.mjs:14`, `werk/escalatie.mjs:76`); `relayMail` voor de dagmail en de teammail (`beveiliging/melding.mjs:16`, `werk/escalatie.mjs:102`); de documentatie per project in `projectdoc` (`beveiliging/bot.mjs:90`). Het scherm van deze module staat in het scherm van Werk (`werk/scherm.js:1397-1453`).
- **Server** (`server.mjs`, `hulp.mjs`, `achtergrond.mjs`, `db.mjs`): `audit`, `eis`, `isId`, `mag`, `vlag` (`beveiliging/bot.mjs:12`, `beveiliging/melding.mjs:15`); het register van achtergrondtaken (`server.mjs:2194-2199`); `openDb` in het script (`beveiliging/bot.mjs:327`); `EIGENAAR` (`server.mjs:316`, `server.mjs:1065`).
- **Sales** (offertes): de route `POST /api/offerteconcept`, intern aangeroepen (`beveiliging/bot.mjs:287`). In welk bestand die route staat is niet nagegaan.
- **Care**: de tabel `care_contract` met de vaste techneut (`beveiliging/bot.mjs:129-131`).
- **Mail** (`mail/`): `maakConcepten` en `metTransactie` voor het mailvoorstel (`beveiliging/melding.mjs:19-20`, `beveiliging/melding.mjs:135`); `feestdag` uit `mail/planblok.mjs` (`beveiliging/melding.mjs:17`); `vraagClaudeCli` uit `mail/weging.mjs` voor de samenvatting (`server.mjs:67`, `server.mjs:2199`).
- **Voortgang** (`voortgang/routes.mjs`): `contactenVan` en `mailboxVan` (`beveiliging/melding.mjs:21`, `voortgang/routes.mjs:57`, `voortgang/routes.mjs:108`).
- **Huisstijl** (`huisstijl/mail.mjs`): `mailHtml` en `mailTekst` voor de mail aan de klant en de teammail (`beveiliging/melding.mjs:14`, `beveiliging/melding.mjs:118`, `beveiliging/melding.mjs:208`).
- **Inbox**: de databasefunctie `inbox_meld` (`beveiliging/melding.mjs:48`, `migraties/1080-inbox.sql:25`).
- **Klantportaal** (`klantportaal/smtp.mjs`): `stuurViaRelay`, via `relayMail` (`werk/escalatie.mjs:104`, `klantportaal/smtp.mjs:74`).

Wat een andere module van deze gebruikt:

- **Klantportaal** (My DZT): `voorKlant` voor het tabblad Security (`klantportaal/routes.mjs:28`, `klantportaal/routes.mjs:384`, `klantportaal/scherm.js:411-420`). De knop in dat tabblad zet bij een klant zonder contract een vraag klaar op het tabblad voor een ticket (`klantportaal/scherm.js:416`).
- **Mail**: de stapel met voorstellen leest `advisory_treffer` om op de kaart de klant en het aantal updates te tonen (`mail/stapel.mjs:282-287`); Command geeft het voorstel de labels "beveiligingsupdate" en "Klant" (`app.js:4609`, `app.js:4624`).
- **Werk**: de escalatie slaat tickets met de bron `beveiliging` over en geeft de verantwoordelijke van de week hooguit één belletje per dag, met de soort `escalatie` (`werk/escalatie.mjs:134-142`).
- **Klanten**: de route `POST /api/werkklant/:id/technisch` zet het vinkje technisch contact, voor wie `deal.schrijven` heeft (`klanten/routes.mjs:399-402`); het vinkje staat op de klantkaart in het scherm van Werk (`werk/scherm.js:799-803`). Deze module leest het vinkje (`beveiliging/melding.mjs:140`).
- **Licentie**: het licentieoverzicht leest de XProtect-versie uit `projectdoc_software` (`licentie/licentie.mjs:337`).
- **Inbox**: toont de soort `beveiliging` als "Beveiligingsupdate" in de groep Systeem (`inbox/inbox.js:18`, `inbox/inbox.js:65`).
- **Portaal** (Home): de regel Beveiliging voor de eigenaar leest `GET /api/beveiliging` (`portaal/portaal.js:100-107`); hier beschreven als BEV-17.

## Extern

| Waarheen | Wat erheen gaat | Wat terugkomt | Vindplaats |
|---|---|---|---|
| `api.msrc.microsoft.com` | Een GET zonder eigen gegevens | De lijst van documenten en per document de kwetsbaarheden (CVRF) | `beveiliging/bronnen.mjs:10`, `beveiliging/bot.mjs:57`, `beveiliging/bot.mjs:60` |
| `raw.githubusercontent.com` (CVE.org, cvelistV5) | Een GET zonder eigen gegevens | Het wijzigingslog en per CVE het record | `beveiliging/bronnen.mjs:9`, `beveiliging/bot.mjs:70`, `beveiliging/bot.mjs:74` |
| `www.cisa.gov` | Een GET zonder eigen gegevens | De KEV-lijst | `beveiliging/bronnen.mjs:11`, `beveiliging/bot.mjs:50` |
| `msrc.microsoft.com`, `www.cve.org` | Niets; alleen als link in een melding | Niets | `beveiliging/bronnen.mjs:47`, `beveiliging/bronnen.mjs:86`, `beveiliging/bronnen.mjs:92` |
| De Workspace-relay (SMTP) | De dagmail en de teammail, via `relayMail` | De stand van het versturen | `beveiliging/melding.mjs:80`, `beveiliging/melding.mjs:239`, `werk/escalatie.mjs:102-108` |
| Het taalmodel via `vraagClaudeCli` | De openbare titel en omschrijving van een melding | Een samenvatting | `beveiliging/bot.mjs:212-214`, `server.mjs:2199` |

Elke aanvraag aan een bron heeft de koppen `Accept: application/json` en een vaste `User-Agent` (`beveiliging/bronnen.mjs:16`).

In teksten staan links naar `service.dztechnologies.dev` (`beveiliging/bot.mjs:201`, `beveiliging/melding.mjs:26`, `beveiliging/melding.mjs:183`) en `mijn.dztechnologies.dev` (`beveiliging/melding.mjs:89`, `beveiliging/melding.mjs:115`).

## Claude (MCP)

De module heeft geen MCP-tools: in [inventaris/mcp-tools.md](../../../inventaris/mcp-tools.md) komt `beveiliging` niet voor. Een agent heeft op de routes geen toegang (`beveiliging/bot.mjs:246-247`).
