# BEV-04 Meldingen matchen op de documentatie: treffers per klant

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem legt elke melding van de laatste 60 dagen naast de gedocumenteerde apparaten en software van klanten en legt per melding per klant één treffer vast, met de geraakte apparaten, de zekerheid (zeker of waarschijnlijk) en of de klant een lopend Care-contract heeft.
- **Stand in v1:** aan. In de stand `aan` krijgt een nieuwe treffer de stand `nieuw`, anders `schaduw` (`beveiliging/bot.mjs:119`); met de beginwaarden van de vlaggen is dat `schaduw` (`migraties/1435-securitybot.sql:72-73`).
- **Wie:** niemand; een achtergrondtaak.
- **Schermen:** geen scherm; de treffers staan in de lijst (BEV-07).
- **Routes, functie of taak:** geen route; de taak `beveiliging` (`server.mjs:2194`); `matchRonde` (`beveiliging/bot.mjs:102-125`), `apparaten` (`beveiliging/bot.mjs:89-98`), `matchAdvisory` (`beveiliging/match.mjs:101-167`).
- **Regels:**
  - Welke apparaten meetellen: `projectdoc` van de soorten camera, server, client, netwerk, intercom en toegang, bij een actief project van een actieve klant die geen demo is en niet het eigen bedrijf (een patroon op de klantnaam) (`beveiliging/bot.mjs:23`, `beveiliging/bot.mjs:90-93`).
  - Welke meldingen: `greatest(gezien, bijgewerkt)` in de laatste 60 dagen (`beveiliging/bot.mjs:105`).
  - Microsoft: de maandmelding raakt alleen servers; een losse melding ook clients. Is de Windows-versie bekend en staat die in de melding, dan zeker; bekend en niet in de melding, of niet te herkennen, dan geen treffer. Is de versie onbekend, dan waarschijnlijk, behalve als merk, model of naam past op een lijst van systemen zonder Windows (`beveiliging/match.mjs:111-121`, `beveiliging/match.mjs:35-36`, `beveiliging/match.mjs:86-92`).
  - TeamViewer en RustDesk: een apparaat telt als er een versie in de software staat of als het een toegangsregel is waarvan naam, model of notitie op het merk past (`beveiliging/match.mjs:128-135`, `beveiliging/bot.mjs:91`).
  - XProtect: servers bij een serverproduct of de Smart Client, clients bij de Smart Client, of een apparaat van dat merk waarvan het model in de productnaam staat; een server zonder bekende versie die op de lijst zonder Windows past telt niet (`beveiliging/match.mjs:136-146`).
  - De andere fabrikanten: het merk moet in merk of model staan. Daarna telt het apparaat als het model (minstens 4 tekens) in de productnaam staat, of als het product de firmwarefamilie van het merk is en de melding hoog, kritiek of misbruikt is (`beveiliging/match.mjs:147-158`).
  - De versie: valt de bekende versie in een geraakt bereik dan zeker; bekend en buiten elk bereik dan geen treffer; onbekend of een bereik dat niets zegt dan waarschijnlijk (`beveiliging/match.mjs:52-72`, `beveiliging/match.mjs:134`, `beveiliging/match.mjs:145`, `beveiliging/match.mjs:156`). Bij de andere fabrikanten is de versie `projectdoc.firmware` (`beveiliging/match.mjs:155`).
  - Per klant één treffer: alle geraakte apparaten samen, zeker zodra één apparaat zeker is, met het project waar de meeste apparaten onder vallen (`beveiliging/match.mjs:162-166`).
  - Het contract is de uitkomst van `CARE_SQL` op het moment van schrijven: een lopend Care-contract van de klant of van de klant waar hij via loopt (`beveiliging/bot.mjs:114`, `werk/kern.mjs:17-19`).
  - Opnieuw matchen: een bestaande treffer wordt alleen bijgewerkt in de stand `schaduw` of `nieuw` en alleen als apparaten, zekerheid of contract veranderden; de stand zelf verandert daarbij niet (`beveiliging/bot.mjs:115-118`).
  - Een treffer in de stand `schaduw` of `nieuw` zonder ticket en zonder offerte wordt verwijderd als de klant niet meer geraakt is (`beveiliging/bot.mjs:110-111`).
  - Per melding per klant hooguit één rij (`migraties/1435-securitybot.sql:42`).
- **Gegevens:** leest `advisory`, `projectdoc`, `projectdoc_software`, `project`, `klant`, `care_contract`, `feature_flag`; schrijft `advisory_treffer`.
- **Toets:** `beveiliging/toets.mjs:12` (versies), `beveiliging/toets.mjs:40` (matchen, puur), `beveiliging/toets.mjs:131-138` (schaduw), `beveiliging/toets.mjs:163-172` (versie bekend en bijgewerkt).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `matchRonde`, `apparaten`, `alsAdvisory`, `DZT_ZELF` | `beveiliging/bot.mjs:102`, `beveiliging/bot.mjs:89`, `beveiliging/bot.mjs:99`, `beveiliging/bot.mjs:23` |
| `matchAdvisory` | `beveiliging/match.mjs:101` |
| `FABRIKANTEN`, `GEEN_WINDOWS`, `GEEN_WINDOWS_CLIENT` | `beveiliging/match.mjs:11`, `beveiliging/match.mjs:35`, `beveiliging/match.mjs:36` |
| `versieGetallen`, `vergelijk`, `inBereik`, `geraakt`, `windowsSleutel` | `beveiliging/match.mjs:39`, `beveiliging/match.mjs:47`, `beveiliging/match.mjs:52`, `beveiliging/match.mjs:67`, `beveiliging/match.mjs:86` |
| `CARE_SQL` (module Werk) | `werk/kern.mjs:17` |
