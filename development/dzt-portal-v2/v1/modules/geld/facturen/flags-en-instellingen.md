# Facturen: flags en instellingen

**Module:** [Facturen](facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

De bestanden van deze module lezen geen feature-flag.

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `mcp.factuur` (module Claude-koppeling) | De drie factuurtools via Claude (concept maken, pro forma, concepten lezen), alleen voor de eigenaar | `false` | `migraties/1505-mcp-factuur.sql:5-7`; gebruikt in `urenmcp/mcp.mjs:71`, `urenmcp/mcp.mjs:1462` |

## Instellingen in de database

| Sleutel | Wat | Vindplaats |
|---|---|---|
| `instelling` `bedrijf` | Naam, adres, KvK, btw-id, IBAN, BIC, e-mail, telefoon, `betaaltermijn_dagen` | `facturen.mjs:165`, `facturen.mjs:671-685` |
| `instelling` `bon_opslag` (module Declaraties) | Opslag op doorbelaste bonnen in basispunten | `declaraties.mjs:39`, `facturen.mjs:244`, `facturen.mjs:369` |
| `klant.btw_behandeling`, `taal`, `betaaltermijn_dagen`, `juridische_naam`, `factuur_email` | Per klant: btw, taal van PDF en mail, termijn, naam op de factuur, vaste ontvanger | `migraties/011-facturen.sql:11-13`, `facturen.mjs:385-392` |
| `project.facturatiemodel` | `nacalculatie`, `vaste_prijs`, `termijnen` of `care`; alleen `nacalculatie` en `care` geven een urenvoorstel | `migraties/011-facturen.sql:7-8`, `facturen.mjs:173` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Uitgeven vanaf en uren vanaf | `2026-11-28` (`UITGIFTE_VANAF`, `UREN_VANAF`) | `facturen.mjs:84-87` |
| Btw per behandeling | `nl` 2100, `verlegd_eu` 0, `export` 0 | `facturen.mjs:23` |
| Verplichte bedrijfsgegevens | naam, adres, KvK, btw-id, IBAN | `facturen.mjs:61` |
| Wachten op het slot bij uitgeven | 5 s | `facturen.mjs:501` |
| Wachten op de Harvest-lezer | 4 s | `facturen.mjs:294` |
| Lijkt dubbel: venster | 30 dagen voor het maken van het concept | `facturen.mjs:35`, `facturen.mjs:37` |
| Lijkt dubbel: bedragverschil bij Harvest | 2 cent | `facturen.mjs:39` |
| Invulveld | 2 tot 200 tekens tussen haken, niet `[OF-` | `facturen.mjs:45` |
| Wachttijd mailcontrole | 30 minuten | `facturen.mjs:147` |
| Keuzelijst ontvangers | hooguit 10 | `facturen.mjs:319` |
| Adressen per mail | hooguit 5, totaal 600 tekens | `hulp.mjs:38` |
| Omschrijving factuur, referentie, regel | 2000, 200, 500 tekens | `facturen.mjs:334`, `facturen.mjs:407-408`, `facturen.mjs:202` |
| Bedrag van een vrije regel | hooguit 12 cijfers | `facturen.mjs:202` |
| Reden afboeken, notitie betaling, toelichting annuleren, reden credit | 300, 300, 200, 500 tekens | `facturen.mjs:420`, `facturen.mjs:597`, `facturen.mjs:486`, `facturen.mjs:561` |
| Onderwerp en tekst mail | 300 en 5000 tekens | `facturen.mjs:618` |
| Betaaltermijn | 0 tot 120 dagen, standaard 30 | `facturen.mjs:682-683`, `facturen.mjs:526` |
| Chrome stoppen na | 60 s; `--virtual-time-budget=8000` | `factuur_pdf.mjs:143`, `factuur_pdf.mjs:139` |
| Chrome-pad | twee vaste paden op Windows | `factuur_pdf.mjs:22` |
| Back-up na uitgeven | 60 s later, 30 nieuwste | `backup.mjs:239`, `backup.mjs:245` |
| Geld | hooguit 20 cijfers in centen | `geld.mjs:3` |

## Omgeving

| Variabele | Wat | Vindplaats |
|---|---|---|
| `UREN_PG` | Gezet: geen back-up na uitgeven en geen taak `factuurmail` | `server.mjs:1765`, `server.mjs:2262` |
| `PROEF_FACTUREN=1` | Vult het Harvest-archief met verzonnen facturen voor een proef | `scripts/proef.mjs:73-75` |

## Op het toestel

Command bewaart de lijst `/api/facturen` en de details van de nieuwste 25 facturen in de cache van het toestel (zie [offline-en-toestellen](offline-en-toestellen.md)). Het scherm Facturen bewaart zijn filters alleen in het geheugen van de pagina (`sales/schermen.js:1382`).
