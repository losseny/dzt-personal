# TPO-21 De hoofdtoets: opzet

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `toets.mjs` is één doorlopend script dat een echte server van het portaal start op een eigen database met nagebootste bronnen. Met verzoeken over HTTP en met vragen aan de database gaat het na of de regels van veel modules gelden.
- **Stand in v1:** aan; `node toets.mjs` is de derde stap van `toets:keten` (`package.json:18`), de vijfde van de volle keten.
- **Wie:** wie de keten of `node toets.mjs` draait.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; het script `toets.mjs` (3108 regels). Dit bestand beschrijft de opzet; de onderwerpen staan in [TPO-22](tpo-22-de-hoofdtoets-de-blokken.md).
- **Regels:**
  - Geen testrunner: het script gebruikt `node:assert/strict` en loopt van boven naar beneden binnen één `try` (`toets.mjs:4`, `toets.mjs:36`). De eerste bewering die niet klopt, stopt het script. Op het meetpunt staan er 1333 regels met `assert.` in (eigen telling).
  - Slaagt alles, dan is de laatste uitvoer `toets geslaagd` (`toets.mjs:3102`).
  - Het script maakt een tijdelijke map voor back-ups en dumps en ruimt die op aan het eind (`toets.mjs:12-13`, `toets.mjs:3107`).
  - Het vraagt een lege database (`{ leeg: true }`), omdat het `migreer` zelf toetst vanaf een database uit een oudere fase (`toets.mjs:15`).
  - Voor het importeren van de code van het portaal zet het `UREN_PG`, `UREN_PG_EIGENAAR`, `UREN_BACKUP_MAP` en `UREN_REGELS_MAP` op de toetsdatabase en de tijdelijke map (`toets.mjs:17-20`); de modules worden daarna pas geïmporteerd (`toets.mjs:22-30`).
  - Het opent twee verbindingen: een als eigenaar-rol en een als de gewone rol van de server (`toets.mjs:32-33`).
  - Het eerste blok zet de database terug naar de stand van fase 1 en neemt hem over. Dat gebeurt achter een advisory lock met het getal `55433` in de database `postgres` van het cluster, zodat één run tegelijk dit doet (`toets.mjs:38-42`, `toets.mjs:57`).
  - De server wordt in hetzelfde proces gemaakt met `maakServer`, met nagebootste bronnen als parameter: de routeberekening, de offerte-PDF, Notion, de klok, de agenda, het koppelen van Google, de factuur-PDF en Gmail (`toets.mjs:165-202`, `toets.mjs:204`). Hij luistert op een vrije poort op `127.0.0.1` (`toets.mjs:206`).
  - Wie de aanvrager is, komt in de toets uit de koppen `x-test` en `x-sub` via een eigen functie `wie` (`toets.mjs:205`).
  - De hulpfunctie `vraag(wie, method, pad, body, extra)` doet een verzoek en geeft `{ code, j }`; een `POST` krijgt vanzelf een `idempotency-key` (`toets.mjs:208-214`).
  - De vaste aanvragers zijn vier e-mailadressen in constanten (`toets.mjs:215`, namen niet overgenomen).
  - De klok is te zetten met de variabele `klok`; de server krijgt `nu: () => klok ?? new Date()` (`toets.mjs:182`, `toets.mjs:204`).
  - Voor datums die met de echte klok samenspelen zijn er hulpfuncties: `minstensVandaag`, `plusDag`, `maandagNa`, `nlTijd` (`toets.mjs:216-224`).
  - Later start het script nog twee servers: een als de eigenaar lokaal voor de MCP over echte stdio (`toets.mjs:2698`, `toets.mjs:2702-2704`) en een voor inloggen met Google (`toets.mjs:2785-2786`).
  - Aan het eind, ook na een fout, sluit het de servers en de verbindingen en verwijdert het de database (`toets.mjs:3103-3108`).
- **Gegevens:** de hele database van het portaal in een toetsdatabase; geen productie. Welke tabellen elk blok raakt, staat bij de modules.
- **Toets:** dit is een toets.
- **Zekerheid:** `[gecontroleerd]` voor de opzet (gelezen: `toets.mjs:1-262` en `toets.mjs:3085-3108`). De rest is alleen op de koppen van de blokken gelezen; wat elke bewering precies zegt is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De database en de omgevingsvariabelen | `toets.mjs:12-20` |
| De imports van het portaal | `toets.mjs:22-30` |
| De nagebootste bronnen | `toets.mjs:165-202` |
| `maakServer` in de toets, `wie` | `toets.mjs:204-206` |
| `vraag` | `toets.mjs:208-214` |
| De datumhulpen | `toets.mjs:216-224` |
| Het afsluiten | `toets.mjs:3103-3108` |
