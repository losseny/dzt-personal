# LRN-48 De hele kennisbank exporteren voor offline

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één zelfstandige HTML-pagina met alle artikelen, de plaatjes en de zoekfunctie van de koppeling, die werkt zonder server, internet of AI; of een zip met die pagina en de scripts per artikel.
- **Stand in v1:** achter `learning.kennis.export` (beginwaarde `false`, `migraties/1415-kennis-bijlagen.sql:21-23`; `learning/kennis.mjs:430`) `[gecontroleerd]`.
- **Wie:** het team zoals bij bijlagen toevoegen (`bijlageSchrijver`); anders 403 (`learning/kennis.mjs:431`). De knop staat er alleen voor wie mag (`learning/kennis.mjs:376`, `learning.js:1156`).
- **Schermen:** `#kennis`, de knop Download voor offline (zip) met de datum van de laatste download op dit toestel (`learning.js:1051-1052`, `learning.js:1157`).
- **Routes, functie of taak:** `GET /api/learningkennisexport?vorm=html|zip` (`learning/kennis.mjs:428-455`); `maakExportHtml`, `maakZip`, `zoekCode`, `veiligeNaam` (`learning/kennis-export.mjs:15-109`).
- **Regels:**
  - Boven 40 MB aan plaatjes (gerekend met een derde extra voor base64) gaan de plaatjes eruit, met een melding in de pagina (`learning/kennis-export.mjs:9`, `learning/kennis.mjs:436-438`).
  - De zoekcode komt uit `urenmcp/kenniszoek.mjs`, zonder `export` in de pagina gezet (`learning/kennis-export.mjs:15`).
  - In de pagina staat het veld `door` niet (`learning/kennis-export.mjs:25`); de kop zegt "alleen voor DZT, niet delen buiten DZT" (`learning/kennis-export.mjs:38`).
  - In de zip alleen de laatste niet-vervallen versie per bijlage, in `scripts/<titel>/<naam>`, dubbele namen eruit (`learning/kennis.mjs:444-449`).
  - Audit `kennis.export` met alleen aantallen en de vorm (`learning/kennis.mjs:452`).
- **Gegevens:** leest `kennis_item`, `kennis_beeld`, `kennis_bijlage`; schrijft `audit_event`.
- **Toets:** `learning/toets.mjs:895`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/learningkennisexport'` | `learning/kennis.mjs:428` |
| `maakExportHtml`, `maakZip`, `BEELDEN_MAX` | `learning/kennis-export.mjs:24`, `learning/kennis-export.mjs:90`, `learning/kennis-export.mjs:9` |
| `kennisExportKnop` | `learning.js:1051` |
