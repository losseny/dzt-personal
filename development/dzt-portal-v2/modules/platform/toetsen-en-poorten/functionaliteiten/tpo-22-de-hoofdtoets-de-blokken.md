# TPO-22 De hoofdtoets: de blokken

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de onderwerpen die `toets.mjs` na elkaar toetst. Elk blok begint met een kopregel in commentaar. Dit bestand is de inhoudsopgave; wat een blok dekt, staat in `toetsen.md` van de module waar het onderwerp bij hoort.
- **Stand in v1:** aan (`package.json:18`).
- **Wie:** wie de keten of `node toets.mjs` draait.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; de blokken in `toets.mjs` hieronder.
- **Regels:** de blokken draaien in deze volgorde in één proces op één database. Een later blok gebruikt de gegevens die een eerder blok heeft gemaakt (bijvoorbeeld de gebruikers uit de Harvest-import van `toets.mjs:94` in de aanvragers van `toets.mjs:215`). Een blok is daardoor niet los te draaien.
- **Gegevens:** zie de modules.
- **Toets:** dit is een toets.
- **Zekerheid:** `[gecontroleerd]` voor de koppen en hun regelnummers (gezocht op de kopregels met streepjes); de inhoud van de blokken is niet gelezen `[onbekend]`. Een blok bevat soms meer onderwerpen dan de kop zegt: tussen `toets.mjs:545` en `toets.mjs:750` en tussen `toets.mjs:1029` en `toets.mjs:1403` staan geen kopregels in deze vorm.

## De blokken

| Regel | Kop in de code |
|---|---|
| `toets.mjs:37` | FUND-01: migraties, vanaf een database uit fase 1 |
| `toets.mjs:72` | FUND-08 (database): de runtime-rol kan audit en rechten niet wijzigen en geen vergrendelde uren |
| `toets.mjs:94` | Harvest-import (als eigenaar), in minuten, idempotent |
| `toets.mjs:163` | server (runtime-rol), nep-PDF, nep-Notion |
| `toets.mjs:226` | identiteit: Access issuer + subject |
| `toets.mjs:263` | FUND-04: hele minuten |
| `toets.mjs:278` | FUND-06: versiecontrole |
| `toets.mjs:288` | FUND-05: idempotentie (Idempotency-Key) |
| `toets.mjs:336` | FUND-02: rechtenmatrix |
| `toets.mjs:377` | gebruikersbeheer: wijzigen, Access-koppeling resetten, verwijderen |
| `toets.mjs:437` | FUND-08 (API): audit in dezelfde transactie |
| `toets.mjs:445` | CSV |
| `toets.mjs:453` | UREN-001 weekroute, AUTH-002, DATA-003, DATA-004 |
| `toets.mjs:518` | gecontroleerde correctie |
| `toets.mjs:534` | UREN-008 en de import: Harvest raakt geen regels uit DZT Uren en geen ingediende of goedgekeurde week |
| `toets.mjs:545` | tarieven en FIN-02 (snapshot bij goedkeuren) |
| `toets.mjs:750` | module 4: bankafschrift (CAMT.053) inlezen, saldocontrole, betaling herkennen en op bevestiging koppelen |
| `toets.mjs:836` | Care-contract: vast bedrag per maand met 4 uur; meerwerk daarboven na afloop van de periode |
| `toets.mjs:909` | timer (UREN-007): over middernacht en over de overgang naar wintertijd |
| `toets.mjs:933` | agenda: alleen de eigen agenda, alleen suggesties |
| `toets.mjs:1029` | agenda per medewerker: koppelen, automatisch overnemen, ontkoppelen |
| `toets.mjs:1403` | FUND-07: offertes, onveranderlijke versies, centen |
| `toets.mjs:1493` | koppelingen met Notion (nep) |
| `toets.mjs:1511` | FUND-09: back-up (versleutelde Drive-kopie, nep-Drive) en herstelproef |
| `toets.mjs:1572` | Module 5B: offerte opstellen |
| `toets.mjs:1607` | productdatabase: inkoop met historie; offerte met producten en aantallen |
| `toets.mjs:1682` | productdatabase als regelbasis (migratie 1586) |
| `toets.mjs:1764` | leveranciers en contacten als tabel (migratie 1587) |
| `toets.mjs:1795` | offerte als concept in Gmail |
| `toets.mjs:1955` | vertrekadres (migratie 024) |
| `toets.mjs:1988` | betaalwijzen per vervoer (migratie 601) |
| `toets.mjs:2002` | uren importeren (CSV of Excel) |
| `toets.mjs:2052` | ritten (module 3A) |
| `toets.mjs:2144` | declaraties (3B) |
| `toets.mjs:2185` | toegang per persoon: een module uit |
| `toets.mjs:2235` | ritformulier (15 oktober 2026) |
| `toets.mjs:2290` | notities: offline-klaar, versies, conflicten, privé |
| `toets.mjs:2569` | servicewerker: afspraken met de mail-sessie |
| `toets.mjs:2676` | overstapcheck (alleen lezen) |
| `toets.mjs:2697` | MCP (echte stdio, als eigenaar lokaal) |
| `toets.mjs:2742` | wie (productie) |
| `toets.mjs:2752` | Access-JWT |
| `toets.mjs:2771` | Inloggen met Google |
| `toets.mjs:2889` | geldfixes (review r2, 15 oktober 2026) |
| `toets.mjs:2988` | invoer in de pagina (uit `sales/schermen.js`) |
| `toets.mjs:3047` | Care-contract bij akkoord (19 november 2026) |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De kopregels van de blokken | `toets.mjs`, regels met `// ----------` |
| De toewijzing van een blok aan een module | `toetsen.md` in de map van die module |
