# LRN-50 De laatste import uit Notion

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een eenmalige import van alle pagina's uit de Notion-database van de kennisbank naar `kennis_item` en `kennis_beeld`, vijf lagen diep, zonder iets te wissen. Daarna is Notion archief.
- **Stand in v1:** aan als opdracht op de server: `node learning/kennis.mjs --laatste-import [--forceer]` (`learning/kennis.mjs:508-525`). Er is geen achtergrondtaak meer die Notion leest `[gecontroleerd]` (in `server.mjs` alleen het commentaar `server.mjs:1938`).
- **Wie:** wie op de server de opdrachtregel heeft; met de databaserol van de eigenaar en de Notion-leessleutel uit de geheimen (`learning/kennis.mjs:512-514`; waarde niet overgenomen).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `laatsteImport` (`learning/kennis.mjs:141-163`); `syncPagina` (`learning/kennis.mjs:110-131`); `notionNaarKennis`, `blokkenNaarTekst`, `beeldenUit`, `haalBeeld` (`learning/kennis.mjs:29-104`).
- **Regels:**
  - Weigert als er al in PostgreSQL is bewerkt (rijen in `kennis_versie`), tenzij `--forceer` (`learning/kennis.mjs:143-144`).
  - Gearchiveerde en weggegooide Notion-pagina's tellen niet (`learning/kennis.mjs:149`). Een artikel dat niet meer in Notion staat, blijft staan (`learning/kennis.mjs:160-161`).
  - Plaatjes alleen via https, png, jpeg, gif of webp, hooguit 6 MB; een plaatje dat niet binnenkwam, zet `bewerkt` op 1970 zodat een volgende ronde het opnieuw probeert (`learning/kennis.mjs:88-104`, `learning/kennis.mjs:128-129`).
  - Bestanden, video, ingesloten pagina's en databases komen alleen als bijschrift of link mee; de titels met verlies worden genoemd (`learning/kennis.mjs:133-135`, `learning/kennis.mjs:523`).
  - De Notion-id van de database staat als constante in de code (`learning/kennis.mjs:19`).
- **Gegevens:** schrijft `kennis_item`, `kennis_beeld`; leest `kennis_versie`. Extern: `api.notion.com`.
- **Toets:** `learning/toets.mjs:911-920` (blokken naar tekst en de sync met een nep-Notion) `[gecontroleerd]` voor de regels die daar staan.
- **Zekerheid:** `[gecontroleerd]`. Of de laatste import in productie al gedraaid heeft: `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `laatsteImport`, `syncPagina`, `KENNIS_DB` | `learning/kennis.mjs:141`, `learning/kennis.mjs:110`, `learning/kennis.mjs:19` |
| `blokkenNaarTekst` (ook gebruikt door andere modules) | `learning/kennis.mjs:45` |
| De opdrachtregel | `learning/kennis.mjs:509` |
