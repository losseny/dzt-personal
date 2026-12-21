# Samenwerking: flags en instellingen

**Module:** [Samenwerking](samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `codex.publicatie` | Uit: de opdracht `publiceer` weigert. Aan: een gereviewde en goedgekeurde commit mag door het script worden samengevoegd. De routes en het blok in het portaal werken in beide standen; het antwoord van `GET /api/codexpublicatie` geeft de stand mee als `aan` | `false` | `migraties/1506-codex-publicatie.sql:19-21`, `scripts/codex.mjs:63`, `codex/publicatie.mjs:33`, `portaal/portaal.js:1592` |

Release notes hebben geen flag.

## Omgevingsvariabelen

| Naam | Wat hij doet | Vindplaats |
|---|---|---|
| `DZT_AGENT` | Met de waarde `codex` weigeren `review`, `aan` en `uit` | `scripts/codex.mjs:54`, `scripts/codex.mjs:94` |

## Vaste grenzen uit de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Uitrolvensters voor Codex | 08:00-08:30, 12:30-13:00, 18:00-18:30 (`Europe/Amsterdam`) | `codex/publicatie.mjs:18-22` |
| Paden per aanvraag | 1 tot 40 | `codex/publicatie.mjs:15`, `migraties/1506-codex-publicatie.sql:11` |
| Titel van een aanvraag | 1 tot 120 tekens, één regel | `scripts/codex.mjs:38`, `migraties/1506-codex-publicatie.sql:12` |
| Naam van de branch | `codex/` plus 1 tot 60 tekens uit kleine letters, cijfers en streepjes | `scripts/codex.mjs:40`, `migraties/1506-codex-publicatie.sql:8` |
| Reden bij een aanvraag | hooguit 200 tekens | `migraties/1506-codex-publicatie.sql:16` |
| Rijen in `GET /api/codexpublicatie` | 20 | `codex/publicatie.mjs:32` |
| Rijen in de stand op de opdrachtregel | 10 | `scripts/codex.mjs:101` |
| De productiemap en de hoofdbranch in het script | vaste waarden `PROD` en `HOOFD` | `scripts/codex.mjs:15` |
| Adressen van de controle na samenvoegen | `/api/health` en `/portaal.js` op `127.0.0.1:8096` | `scripts/codex.mjs:28-29` |
| Titel van een release note | 3 tot 120 tekens | `releases/releases.mjs:52`, `migraties/1199-releases.sql:13` |
| Punten per release note | 1 tot 8, elk 3 tot 400 tekens | `releases/releases.mjs:52`, `migraties/1199-releases.sql:14` |
| Volgnummer in een versie | 1 tot 3 cijfers | `migraties/1199-releases.sql:11` |
| Pogingen voor een vrij versienummer | 10 | `releases/releases.mjs:59-63` |
| Rijen in `GET /api/releases` | 20 | `releases/releases.mjs:27` |
| Nieuw voor wie nog nooit Gezien klikte | releases van de laatste zeven dagen | `releases/releases.mjs:25` |
| Rijen in `release.mjs lijst` zonder getal | 10 | `releases/release.mjs:27` |
| Klantnaam die een note voor het team tegenhoudt | vier tekens of meer, als heel woord | `hulp.mjs:28-29` |
| Wachttijd van het scherm op `GET /api/releases` | `15_000` (milliseconden) | `inbox/inbox.js:405` |

## Op het toestel

De module bewaart niets op het toestel: het venster Wat is er nieuw houdt de lijst alleen in het geheugen van de pagina (`inbox/inbox.js:365`, `inbox/inbox.js:370`).
