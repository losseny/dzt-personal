# Schil: regels en grenzen

**Module:** [Schil](schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat de module altijd afdwingt of nooit doet, los van één functionaliteit.

## De schil in de browser

- **De schil verbergt, de server beslist.** Het menu, de knoppen in de kopbalk en de regels in het zoekvenster worden getoond op grond van `/api/ik` (`dzt-schil.js:717`, `dzt-schil.js:893`); er is in `dzt-schil.js` geen eigen toegangscontrole op gegevens. De commentaren zeggen dat de server opnieuw keurt (`dzt-schil.js:660`, `dzt-schil.js:1079`, `dzt-schil.js:1147`). `[gecontroleerd]` voor het script; de sloten op de server horen bij de module identiteit.
- **Een Idempotency-Key bij elke wijziging.** De gedeelde `api` en elk los `fetch` met `POST` in het script zetten de kop `idempotency-key` (`dzt-schil.js:434`, `dzt-schil.js:739`, `dzt-schil.js:774`, `dzt-schil.js:818`, `dzt-schil.js:1137`).
- **Geen omleiding volgen.** De gedeelde `api` vraagt met `redirect: 'manual'`; een omleiding telt als een verlopen aanmelding (`dzt-schil.js:433`, `dzt-schil.js:442`).
- **Nooit een leeg antwoord bewaren.** Een `GET` zonder JSON of met een afgebroken antwoord geeft de kopie of een fout, nooit `{}` (`dzt-schil.js:443-449`, `dzt-schil.js:452-458`).
- **Privacy op het toestel.** Uit elke kopie gaan de velden die op `VERBODEN` passen (`dzt-schil.js:237-239`). Alleen paden die de pagina zelf noemt worden bewaard (`dzt-schil.js:295`, `dzt-schil.js:310`, `dzt-schil.js:313`). Volgens het commentaar vragen Sales en Marketing het nooit (`dzt-schil.js:218-219`); `portaal/toets.mjs:413` bewaakt dat.
- **Alleen wat de server zelf zei telt.** `na` werkt alleen met een `id` dat een geheel getal is en niet uit de kopie kwam (`dzt-schil.js:401`).
- **De werker geeft `/api/` nooit uit een cache** (`schilwerker.js:30`).
- **Niets zonder opslag laten breken.** Elke lees- of schrijfactie op `localStorage` staat in een `try` (bijvoorbeeld `dzt-schil.js:7`, `dzt-schil.js:42`, `dzt-schil.js:240-243`, `dzt-schil.js:899`, `dzt-schil.js:1399`).
- **Links uit zoekresultaten.** Alleen een eigen pad, een hash of `https://` wordt een link (`dzt-schil.js:1092`).
- **Geen lus bij herladen.** Command herlaadt ten hoogste één keer per sessie (`dzt-schil.js:1384-1386`).

## Huisstijl

- **Alleen de eigen kring.** Elke route begint met `kring(ik)`; een ander krijgt 404 (`huisstijl/routes.mjs:69`, `huisstijl/routes.mjs:89`, `huisstijl/routes.mjs:99`, `huisstijl/routes.mjs:143`, `huisstijl/routes.mjs:149`, `huisstijl/routes.mjs:155`).
- **Een document is een concept van de maker.** Alleen de maker en de eigenaar openen het (`huisstijl/routes.mjs:78-82`). De code van deze map verstuurt niets en schrijft niet naar een andere module (`huisstijl/routes.mjs:12-13`).
- **Niets wordt gewijzigd of gewist.** Een nieuwe versie is een nieuwe rij; de runtime-rol mag geen `UPDATE` of `DELETE` (`migraties/1340-mcp-stijl.sql:5`, `migraties/1340-mcp-stijl.sql:31-32`).
- **Geen opmaak uit het verzoek.** Alle tekst wordt ge-escaped; alleen `**vet**` wordt vet (`huisstijl/document.mjs:166`, `huisstijl/mail.mjs:15`).
- **De inhoudsregels** van [SCH-44](functionaliteiten/huisstijl/sch-44-keuring-van-vorm-en-inhoud.md) gelden voor elk document en elke mail via de routes (`huisstijl/routes.mjs:109-110`, `huisstijl/routes.mjs:161-162`).
- **Daglimiet.** Ten hoogste 30 documenten per persoon per dag, achter een slot per persoon (`huisstijl/routes.mjs:26`, `huisstijl/routes.mjs:121-125`).
- **Sloten.** `pg_advisory_xact_lock(1340, <id van de persoon>)` en `pg_advisory_xact_lock(1340, hashtext(<reeks>))` (`huisstijl/routes.mjs:117`, `huisstijl/routes.mjs:121`).
- **Audit.** De module schrijft één audit-actie: `stijl.document` op het type `stijl_document`, met versie, groen, soort, lezer en `via_claude`; geen titel of inhoud (`huisstijl/routes.mjs:138`). De mail en het lezen schrijven geen audit.
- **Idempotentie.** De route `POST /api/stijldocumenten` heeft zelf geen sleutel; de MCP-tool geeft `opdracht_id` door aan zijn eigen schrijflaag (`urenmcp/mcp.mjs:1039-1040`; module van de MCP).
- **Een vaste kopie wordt niet hier gewijzigd.** De toets faalt als een kopie afwijkt van `huisstijl/bron.json` (`huisstijl/bijwerken.mjs:8-10`, `huisstijl/toets.mjs:22`).
- **De controle draait geïsoleerd.** Python start met `-I`, krijgt de PDF op stdin en geeft alleen paginanummers terug (`huisstijl/routes.mjs:48`, `huisstijl/controle.py:7-8`).
