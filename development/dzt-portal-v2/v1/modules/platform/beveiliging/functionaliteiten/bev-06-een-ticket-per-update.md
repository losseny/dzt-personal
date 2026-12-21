# BEV-06 Eén ticket per update bij klanten met contract

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in de stand `aan` maakt het systeem voor de nieuwe treffers bij klanten met een contract één ticket per update, met de meldingen en de klanten in de omschrijving. Een treffer die later bij dezelfde update komt, hangt aan het bestaande ticket.
- **Stand in v1:** schaduw: alleen in de stand `aan` (`beveiliging/bot.mjs:123`); de beginwaarden van de vlaggen geven `schaduw` (`migraties/1435-securitybot.sql:72-73`).
- **Wie:** niemand; een achtergrondtaak. Het ticket heeft geen maker en geen eigenaar (`beveiliging/bot.mjs:180`).
- **Schermen:** geen eigen scherm; het ticket staat in Werk. De kaart in de lijst toont een knop naar het ticket (`werk/scherm.js:1406`).
- **Routes, functie of taak:** geen route; `ticketRonde` (`beveiliging/bot.mjs:161-189`) vanuit `matchRonde` (`beveiliging/bot.mjs:123`); `updateVan` (`beveiliging/bot.mjs:151-157`); `ticketTekst` (`beveiliging/bot.mjs:191-203`); `maakTicket` van de module Werk (`werk/routes.mjs:94`).
- **Regels:**
  - Alleen treffers met de stand `nieuw`, met contract en zonder ticket; misbruikt eerst; hooguit `TICKETS_MAX * 10` (200) treffers per ronde (`beveiliging/bot.mjs:21`, `beveiliging/bot.mjs:162-164`).
  - Welke update: bij Microsoft de sleutel van de melding zelf; bij de rest de fabrikant uit het eerste product plus de maand waarin de melding voor het eerst is gezien (`beveiliging/bot.mjs:151-157`). De naam is bij de rest de fabrikant met de hoogste versie die het oplost (`beveiliging/bot.mjs:154-156`).
  - Hooguit `TICKETS_MAX` (20) updates per ronde (`beveiliging/bot.mjs:171`).
  - Titel "Nieuwe update: <naam>", hooguit 300 tekens; prioriteit de laagste waarde van de treffers; deadline de vroegste uiterste datum; klant en project alleen ingevuld als de update één klant raakt; bron `beveiliging`; `bronRef` `beveiliging-update:<sleutel>` (`beveiliging/bot.mjs:174-181`).
  - Bestaat er al een ticket met die bron en `bronRef`, dan komt er geen tweede en worden de treffers aan het bestaande gehangen (`werk/routes.mjs:95-98`, `beveiliging/bot.mjs:183`).
  - De omschrijving noemt wat er moet gebeuren, de meldingen (met "wordt actief misbruikt" waar dat geldt), per klant de apparaten, wie, de uiterste datum en de raming. Onderaan staat een link naar `#beveiliging` in Service (`beveiliging/bot.mjs:194-202`). De apparaten gaan zonder IP-adres naar de tekst (`beveiliging/bot.mjs:173`).
  - Ticket maken, audit en het bijwerken van de treffers naar de stand `ticket` gaan in één transactie (`beveiliging/bot.mjs:176-186`).
  - Audit `werkitem.nieuw` alleen bij een nieuw ticket, met de sleutel, de bron en de id's van de treffers (`beveiliging/bot.mjs:182`).
  - De server logt alleen de id's van nieuwe tickets (`server.mjs:2196`).
  - Tickets van de bron `beveiliging` gaan niet langs de trappen van de escalatie; de verantwoordelijke van de week krijgt hooguit één belletje per dag (module Werk, `werk/escalatie.mjs:134-142`).
- **Gegevens:** leest `advisory_treffer`, `advisory`, `klant`, `projectdoc`; schrijft `werkitem` (via `maakTicket`), `advisory_treffer` (`stand`, `werkitem_id`), `audit_event`.
- **Toets:** `beveiliging/toets.mjs:80` (`updateVan`), `beveiliging/toets.mjs:190-208` (aan: ticket, niet dubbel).
- **Zekerheid:** `[gecontroleerd]`; de rest van `maakTicket` na regel 106 is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ticketRonde`, `updateVan`, `ticketTekst`, `TICKETS_MAX` | `beveiliging/bot.mjs:161`, `beveiliging/bot.mjs:151`, `beveiliging/bot.mjs:191`, `beveiliging/bot.mjs:21` |
| `maakTicket` (module Werk) | `werk/routes.mjs:94` |
| De uitzondering in de escalatie (module Werk) | `werk/escalatie.mjs:134` |
| De bron `beveiliging` op `werkitem` | `migraties/1435-securitybot.sql:66-67` |
