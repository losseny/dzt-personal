# KPO-60 Het sjabloon van een webofferte, de demo en de proef van de upload

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een sjabloon in de stijl van DZT dat een zelfstandige bundel maakt met hetzelfde contract als de bundels van buiten (`api/comments`, `api/accept`, `version.json`); een kleine demopagina voor de proefserver; een lokale proef van de upload in twee stappen.
- **Stand in v1:** aan als script; alleen lokaal of voor de wegwerp-database (`webofferte/demo.mjs:1-2`, `webofferte/proef-upload.mjs:1-2`).
- **Wie:** wie het script draait.
- **Schermen:** de pagina in de bundel.
- **Routes, functie of taak:** `maakBundel` en `node webofferte/sjabloon.mjs <uit.zip>` (`webofferte/sjabloon.mjs:74`, `webofferte/sjabloon.mjs:120-123`); `maakWebDemo` (`webofferte/demo.mjs:40-56`), gebruikt door `klantportaal/proef.mjs:70`; `webofferte/proef-upload.mjs`; `maakZip` (`webofferte/toets-zip.mjs:6`).
- **Regels:** het sjabloon vraagt bij accepteren via een link de code uit de mail (`webofferte/sjabloon.mjs:60`, `webofferte/sjabloon.mjs:62`). Lettertypen en logo komen uit `offertekit/assets/` (`webofferte/sjabloon.mjs:10`). De proef van de upload zet de flags `klantportaal`, `uren.mcp` en `mcp.offerte` aan in de wegwerp-database (`webofferte/proef-upload.mjs:18`). Het adres van de eigenaar en fictieve namen staan in de scripts, namen niet overgenomen (`webofferte/proef-upload.mjs:16`, `webofferte/sjabloon.mjs:111`).
- **Gegevens:** de demo schrijft `offerte`, `offerte_web`, `offerte_web_bestand`, `offerte_versie` in de wegwerp-database.
- **Toets:** `webofferte/toets-zip.mjs` is een hulpbestand van de toets.
- **Zekerheid:** `[gecontroleerd]`; de opbouw van de pagina in het sjabloon (regels 40-119) niet regel voor regel gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakBundel`, `VOORBEELD` | `webofferte/sjabloon.mjs:74`, `webofferte/sjabloon.mjs:111` |
| `maakWebDemo`, `maakZip` | `webofferte/demo.mjs:40`, `webofferte/toets-zip.mjs:6` |
