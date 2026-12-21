# BEV-19 De ronde van de bot en zijn drie standen

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk half uur loopt één ronde die de stappen van de bot in een vaste volgorde uitvoert. Wat er in een ronde gebeurt hangt af van de stand: `uit`, `schaduw` of `aan`.
- **Stand in v1:** aan; de beginstand is `schaduw` (`migraties/1435-securitybot.sql:72-73`).
- **Wie:** niemand; een achtergrondtaak van de soort `regel` (`achtergrond.mjs:47`).
- **Schermen:** geen scherm. De stand staat in het antwoord van `GET /api/beveiliging` (`beveiliging/bot.mjs:269`).
- **Routes, functie of taak:** geen route; de taak `beveiliging` met het interval `30 * 60e3` (`server.mjs:2194-2198`); `beveiligingRonde` (`beveiliging/bot.mjs:222-236`); `stand` (`beveiliging/bot.mjs:25-28`).
- **Regels:**
  - De stand: `uit` als `beveiliging.bot` uit staat; anders `schaduw` als `beveiliging.bot.schaduw` aan staat; anders `aan` (`beveiliging/bot.mjs:25-28`). De vlaggen worden elke ronde opnieuw gelezen.
  - `uit`: de ronde stopt meteen; er wordt niets opgehaald en niets gematcht (`beveiliging/bot.mjs:223`).
  - `schaduw`: ophalen (BEV-01 tot en met BEV-03), matchen met treffers in de stand `schaduw` (BEV-04) en de teammail als schaduwrij (BEV-15). Geen ticket, geen belletje, geen dagmail, geen mailvoorstel (`beveiliging/bot.mjs:123`, `beveiliging/bot.mjs:229`, `beveiliging/bot.mjs:234`).
  - `aan`: daarbovenop tickets (BEV-06), daarna in deze volgorde belletjes (BEV-12), mailvoorstellen (BEV-14) en de dagmail (BEV-13), daarna de teammail (BEV-15) (`beveiliging/bot.mjs:229-234`).
  - Een fout bij het ophalen stopt de ronde niet: de code van de fout wordt onthouden en het matchen loopt door; de status van de ronde is dan `fout` (`beveiliging/bot.mjs:224-226`, `beveiliging/bot.mjs:235`).
  - Een fout in de mailvoorstellen of de teammail wordt opgevangen (`beveiliging/bot.mjs:231`, `beveiliging/bot.mjs:234`); een fout in het matchen, de tickets, de belletjes of de dagmail niet.
  - De eigenaar voor de belletjes wordt gezocht op het e-mailadres uit de configuratie, bij een actief account (`beveiliging/bot.mjs:230`, `server.mjs:2195`).
  - De server logt een regel als er tickets zijn gemaakt of als het ophalen een fout gaf, met alleen de status, de foutcode en de id's (`server.mjs:2196`).
  - De samenvatting (BEV-11) is een eigen taak en hoort niet bij deze ronde (`server.mjs:2199`).
- **Gegevens:** leest `feature_flag`, `gebruiker`; de rest via de stappen.
- **Toets:** `beveiliging/toets.mjs:131` (schaduw), `beveiliging/toets.mjs:190-192` (aan), `beveiliging/toets.mjs:358-360` (uit: niets ophalen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `beveiligingRonde`, `stand`, `VLAG`, `SCHADUW` | `beveiliging/bot.mjs:222`, `beveiliging/bot.mjs:25`, `beveiliging/bot.mjs:20` |
| De taak `beveiliging` | `server.mjs:2194` |
| Het register van taken (`elke`, module Server) | `achtergrond.mjs:144-148` |
