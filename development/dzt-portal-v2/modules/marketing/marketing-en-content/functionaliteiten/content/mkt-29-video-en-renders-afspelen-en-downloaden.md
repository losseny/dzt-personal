# MKT-29 Video en renders afspelen en downloaden

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het origineel en elke render in de browser afspelen, ook op een telefoon (met Range); een render downloaden.
- **Stand in v1:** achter de flag `content` (true) (MKT-20). `[gecontroleerd]`.
- **Wie:** de eigenaar, alleen eigen video's (`content/routes.mjs:142-143`).
- **Schermen:** de speler in de editor (`content/scherm.js:158`); per render een kaart met speler, knop Downloaden en grootte in MB (`content/scherm.js:257-261`).
- **Routes, functie of taak:** `GET /api/contentvideo/:id?v=<bron of sleutel>[&download]` (`http`, `content/routes.mjs:168-186`), buiten de gewone router (`server.mjs:1592-1593`).
- **Regels:** zonder `v` het origineel, alleen als het er nog is en de upload klaar is; met `v` een bestaande render (`content/routes.mjs:169-170`). Bestaat het bestand niet, 404 (`content/routes.mjs:172-173`). `Range` geeft 206 of 416 (`content/routes.mjs:177-185`). `cache-control: private, no-store`; met `download` een bestandsnaam `dzt-<id>-<v>.<ext>` (`content/routes.mjs:175-176`). Afbreken door de speler is geen fout (`content/routes.mjs:186`).
- **Gegevens:** leest `content_item` en het bestand op schijf.
- **Toets:** `content/toets.mjs:107-113`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `http` (tak `video`) | `content/routes.mjs:168` |
