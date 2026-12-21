# OFF-14 De lange offerte en tekeningen

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een offerte van soort lang krijgt in de PDF drie extra hoofdstukken: Aanpak (de uitleg), Tekeningen (plattegronden met
  bijschrift) en het vaste blok Wie is DZT. Tekeningen zijn toe te voegen als afbeelding of PDF (eerste pagina) en weg te halen.
- **Stand in v1:** aan (`sales.mjs:99-108`, `sales.mjs:1032-1065`). De tekst van Wie is DZT is volgens het commentaar een concept tot de
  eigenaar hem keurt (`offerte-lang.mjs:6`); of hij gekeurd is staat niet in de code `[onbekend]`.
- **Wie:** `offerte.schrijven` voor toevoegen en weghalen (`sales.mjs:1033`, `sales.mjs:1056`); `offerte.lezen` voor het beeld (`sales.mjs:1050`).
- **Schermen:** blokken Aanpak en Tekeningen en beelden in `toonOfferte` (`sales/schermen.js:925-941`, `sales/schermen.js:980-981`).
- **Routes, functie of taak:** `POST /api/offertes/:id/tekeningen` (`sales.mjs:1032`), `GET /api/offertetekeningen/:id` (`sales.mjs:1049`),
  `DELETE /api/offertetekeningen/:id` (`sales.mjs:1055`); `langSecties` (`sales.mjs:99`).
- **Regels:** alleen bij een concept dat geen import is (`sales.mjs:1035`, `sales.mjs:1060`); hooguit zestien tekeningen (`sales.mjs:1036`);
  data als base64 tot 14e6 tekens, bijschrift tot 200 (`sales.mjs:1037-1038`); alleen pdf, jpg, png of webp, herkend aan de eerste bytes
  (`sales.mjs:1040-1041`, `producten.mjs:227-233`); verkleind tot 1600 px PNG met `foto_verklein.py` (`sales.mjs:1042`,
  `producten.mjs:216-226`); verkleind hooguit 3 MB (`sales.mjs:1043`). Toevoegen en weghalen hogen `row_version` op en maken de PDF oud
  (`sales.mjs:1045`, `sales.mjs:1062`). Het scherm slaat eerst de rest op omdat de upload de versie ophoogt (`sales/schermen.js:938`). Het beeld
  gaat met `cache: private, max-age=300` (`sales.mjs:1053`). Audit `offerte.tekening_toegevoegd` en `offerte.tekening_weg`
  (`sales.mjs:1046`, `sales.mjs:1063`). Tekeningen worden alleen in de PDF gezet bij soort lang of met hoofdstukken (`sales.mjs:1085`).
- **Gegevens:** `offerte_tekening` (met `ON DELETE CASCADE`, `migraties/986-offerte-lang.sql:6-13`), `offerte.uitleg`.
- **Toets:** `toets-offerte-uit-mail.mjs:190-197`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes/:id/tekeningen'`, `'GET /api/offertetekeningen/:id'`, `'DELETE /api/offertetekeningen/:id'` | `sales.mjs:1032`, `sales.mjs:1049`, `sales.mjs:1055` |
| `langSecties`, `WIE_IS_DZT`, `LANG_CSS` | `sales.mjs:99`, `offerte-lang.mjs:27`, `offerte-lang.mjs:11` |
| `verklein`, `fotoType` | `producten.mjs:216`, `producten.mjs:227` |
