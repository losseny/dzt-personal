# KLA-02 Klantprofiel in Command

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** alles van één klant op één kaart: kop met logo, type, tier en Care, de projecten als locaties met uren, Notion-project, inkoop, offertes, Care en rapporten, de eindklanten, contactpersonen, Wat doen ze, contracten, facturen, deals en alle offertes. Wat iemand niet mag zien, stuurt de server niet mee.
- **Stand in v1:** aan, zonder flag op de route (`klanten/routes.mjs:276-373`). Het scherm `#klant/<id>` heeft geen eigen plek in het portaal; de eigenaar gaat vanaf `app.` naar `/command#klant/<id>` (`app.js:132`, `app.js:117-122`), op het portaal bestaat `/command` alleen voor hem (`server.mjs:1550`). `[gecontroleerd]`.
- **Wie:** elk account; per onderdeel de rechten uit `zichtbaar` (`klanten/routes.mjs:41-44`): vrije notities uit het profiel alleen `deal.schrijven` (`klanten/routes.mjs:319`, `klanten/routes.mjs:360`, `klanten/routes.mjs:367`); offertes en het bedrag van een Notion-project `offerte.lezen` (`klanten/routes.mjs:292`, `klanten/routes.mjs:321`); facturen en het Care-bedrag `factuur.lezen` (`klanten/routes.mjs:294`, `klanten/routes.mjs:333`), dat recht houdt alleen het account van de eigenaar (`server.mjs:322`, `server.mjs:524`); uren per locatie `rapport.alle` (`klanten/routes.mjs:315`); open deals `deal.lezen` (`klanten/routes.mjs:371`). Rapporten nooit voor het agent-account (`klanten/routes.mjs:301`).
- **Schermen:** Command `#klant/<id>` (`toonKlant`, `app.js:8891-9158`). Knoppen: Voorbereiden en + Notitie (`notitie.schrijven`, module Notities), Samenvoegen (KLA-18), + Project (`beheer.stamdata`, module Projecten), + Rapport (KLA-20), Gegevens wijzigen (KLA-17) (`app.js:9142-9143`, `app.js:9152`, `app.js:8957`). Ook gelezen door Voorbereiden (`app.js:2500`) en de lokale koppeling (`mcp-tools.mjs:233`, `mcp.mjs:238`).
- **Routes, functie of taak:** `GET /api/klanten/:id` (`klanten/routes.mjs:276`).
- **Regels:** 404 als de klant niet bestaat (`klanten/routes.mjs:280`); per locatie alleen de eigen uren, offertes, Care en het gekoppelde Notion-project (`klanten/routes.mjs:327-331`, `app.js:9068-9087`); wat geen project heeft staat op een kaart Algemeen (`app.js:9089-9093`); de netto-som van een offerte uit `totalen`, leeg bij een import zonder regels (`klanten/routes.mjs:334`); facturen hooguit 25 met een teken dat er meer zijn (`klanten/routes.mjs:294-295`, `klanten/routes.mjs:368`); contactpersonen zonder automatische afzenders, primair eerst, dan op naam (`klanten/routes.mjs:359-360`); Notion-projecten zonder koppeling apart (`klanten/routes.mjs:338-339`, `klanten/routes.mjs:366`); `geen_contract` en `care_nu` uit `werk/kern.mjs` (`klanten/routes.mjs:348`); een gouden rand bij lopende Care, niet bij een demo-klant (`app.js:9120`); de melding Geen servicecontract (`app.js:9146`). Met Notion niet gelezen komt het profiel toch, met een melding (`app.js:8936`). Andere onderdelen: KLA-03 tot en met KLA-09.
- **Gegevens:** leest `klant`, `project`, `care_contract`, `offerte`, `factuur`, `klant_document`, `uur`, `externe_ref` en de klantgegevens van KLA-10.
- **Toets:** `klanten/toets.mjs:268` (profiel per locatie), `klanten/toets.mjs:289` (finance zonder vrije notities), `klanten/toets.mjs:346` (Notion faalt).
- **Zekerheid:** `[gecontroleerd]` voor de route en het scherm. De blokken van andere modules op dezelfde kaart (dossier, Care-reis, Mijn DZT, Nieuwe klus, notities) zijn niet gelezen; zie [koppelingen](../../koppelingen.md).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/klanten/:id'`, `perKlant`, `locatiesVan` | `klanten/routes.mjs:276`, `klanten/routes.mjs:335`, `klanten/routes.mjs:327` |
| `toonKlant` | `app.js:8891` |
