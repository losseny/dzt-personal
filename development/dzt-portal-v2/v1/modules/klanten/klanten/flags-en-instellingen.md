# Klanten: flags en instellingen

**Module:** [Klanten](klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `crm.postgres` | Klantgegevens lezen en schrijven in PostgreSQL in plaats van Notion; zonder deze flag geven profiel en contact bewaren 409 en zijn er geen mailsignalen voor Nieuwe klant? | false | `migraties/1216-crm.sql:21-23`, `klanten/crm-db.mjs:15`, `koppeling.mjs:44`, `klanten/crm-schrijf.mjs:90`, `klanten/nieuw.mjs:80` |
| `crm.klanttabel` | Klantprofiel en contactpersonen uit `klant` en `klant_contact` in plaats van `crm_pagina` | false | `migraties/1283-klantprofiel-en-contacten.sql:22-23`, `klanten/crm-db.mjs:33-34`, `klanten/crm-db.mjs:52`, `klanten/crm-schrijf.mjs:74`, `klanten/crm-schrijf.mjs:101`, `klanten/crm-schrijf.mjs:110` |
| `klant.signaal` | Nieuwe klant? in beeld | false | `migraties/1395-nieuwe-klant-signaal.sql:16`, `klanten/nieuw.mjs:20-21` |
| `klant.signaal.schaduw` | Nieuwe klant? alleen tellen in het log | true | `migraties/1395-nieuwe-klant-signaal.sql:17`, `klanten/nieuw.mjs:20-21` |
| `werk` | De klantkaart van het team bestaat (zonder deze flag 404); de projectstand op het profiel in Command | false (`inventaris/vlaggen.md`, rij `werk`) | `werk/spiegel.mjs:19`, `klanten/team.mjs:67`, `klanten/routes.mjs:312` |
| `werk.schrijver` | De inkoop op het profiel uit `werkitem` in plaats van Linear | false (`inventaris/vlaggen.md`, rij `werk.schrijver`, `migraties/1091-werk-schrijver.sql`) | `werk/spiegel.mjs:22`, `klanten/routes.mjs:283` |

`mcp.klanten` (migratie `1342-mcp-groepen-team.sql`) zet de groep klanten van de teamkoppeling aan; dat hoort bij de module Uren-MCP (`inventaris/vlaggen.md`, rij `mcp.klanten`).

## Vaste grenzen in de code

| Wat | Waarde | Vindplaats |
|---|---|---|
| Een lezing van de klantgegevens is geldig | 10 minuten | `klanten/routes.mjs:35` |
| Wachten op de eerste lezing | 7000 ms | `klanten/routes.mjs:35`, `klanten/routes.mjs:79` |
| Opnieuw lezen na een fout | na een minuut | `klanten/routes.mjs:75` |
| De agenda voor het laatste contact | 120 dagen terug, 60 vooruit, 7000 ms | `klanten/routes.mjs:35`, `klanten/routes.mjs:439-441` |
| Recente gesprekken op het profiel | 5 | `klanten/routes.mjs:133` |
| Facturen op het profiel | 25 | `klanten/routes.mjs:294-295`, `klanten/routes.mjs:368` |
| Koppelvoorstellen | 8 | `klanten/kern.mjs:164` |
| Logo in het geheugen | een week, een mislukte poging een dag | `klanten/routes.mjs:220` |
| Logo ophalen | 3 redirects, 4000 ms, 300000 bytes, 5 kandidaten | `klanten/logo.mjs:12`, `klanten/logo.mjs:100` |
| Rapport-PDF | 10 MB | `klanten/documenten.mjs:16` |
| Verzoek met een rapport | 14500000 bytes | `server.mjs:1621` |
| HTML van een rapport | 4000000 tekens | `klanten/team.mjs:36` |
| Profielvelden | domeinen 20, sector 10 namen van 100 tekens, tekst 2000, url 300, mail 200, telefoon 6 tot 40, keuze 100, naam 200 | `klanten/crm-schrijf.mjs:37`, `klanten/crm-schrijf.mjs:47`, `klanten/crm-schrijf.mjs:54-58` |
| Nieuwe klant? | 60 dagen mail, 300 gesprekken, 50 tickets, 12 in beeld | `klanten/nieuw.mjs:23`, `klanten/nieuw.mjs:74`, `klanten/nieuw.mjs:92-93` |
| Klantfeiten | 5 firmwareversies, 8 open tickets in de tekst | `klanten/team.mjs:234`, `klanten/feiten.mjs:28` |
| Vorm | de laatste 5 gesloten tickets | `klanten/team.mjs:157` |
| Klantkaart van het team ververst | elke 60000 ms | `werk/scherm.js:910-914` |
| Klantenoverzicht opnieuw vragen zolang er gelezen wordt | 5 keer, elke 6000 ms | `app.js:8888` |
| Teamkoppeling klant aanmaken | 10 per dag | `urenmcp/mcp.mjs:455` |

De grenzen van de inkoop uit Linear en van het signaal inkoop horen bij `klanten/inkoop.mjs`. Dat bestand hoort sinds het besluit van Losseny van 21 december 2026 bij de module orders-en-po; de grenzen staan nu in [flags en instellingen van orders-en-po](../../sales/orders-en-po/flags-en-instellingen.md) en in [ORD-04](../../sales/orders-en-po/functionaliteiten/overzicht/ord-04-signalen-let-op.md). Welke bron het profiel leest, hangt af van `werk.schrijver` (zie boven).

## Op het toestel

Niets van deze module wordt op het toestel bewaard, behalve wat de schermen van Werk en Command in het algemeen in hun eigen opslag zetten (niet onderzocht). De klantkaart van het team onthoudt per klant welke blokken open of dicht staan, alleen in het geheugen van de pagina (`werk/scherm.js:734`, `werk/scherm.js:828-833`).

## In het geheugen van de server

De lezing van de klantgegevens (`klanten/routes.mjs:51`) en de logo's (`klanten/routes.mjs:52`) staan in het geheugen van het proces en zijn na een herstart weg. Ook de lezing van de inkoop uit Linear staat in het geheugen; die hoort bij `klanten/inkoop.mjs` van de module orders-en-po (zie [flags en instellingen van orders-en-po](../../sales/orders-en-po/flags-en-instellingen.md)).
