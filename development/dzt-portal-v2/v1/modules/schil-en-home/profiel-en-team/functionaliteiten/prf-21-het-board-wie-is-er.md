# PRF-21 Het board: wie is er

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een pagina met bovenaan de eigen stand en daaronder het team, verdeeld in Op kantoor en Niet op kantoor, met per persoon de stand en hooguit één tijd.
- **Stand in v1:** aan; geen flag (`server.mjs:1232`, `kantoorscherm/routes.mjs:132-137`). `[gecontroleerd]`.
- **Wie:** de pagina vraagt de route voor de eigen kring (`kantoorscherm/routes.mjs:133`). De lijst van het team krijgt alleen wie het dashboard mag zien (`magDashboard`) en alleen als de server een agendafunctie heeft; anders is `board` leeg en toont de pagina alleen de eigen keuze (`kantoorscherm/routes.mjs:136`, `kantoorscherm/board.js:23`, `kantoorscherm/board.js:32-34`).
- **Schermen:** `/board` (`kantoorscherm/board.html`, `kantoorscherm/board.js`), geserveerd in `server.mjs:1232`; in `PORTAAL_SCHIL` (`server.mjs:268`); link Wie is er op de kaart van Home (`portaal/portaal.js:1222`).
- **Routes, functie of taak:** `GET /api/aanwezigheid`, het veld `board` (`kantoorscherm/routes.mjs:136`); de stand zelf komt van PRF-19.
- **Regels:** Buiten werktijd staat er dat er niemand op het bord staat (`kantoorscherm/board.js:32`). De pagina ververst elke 60 seconden zolang het tabblad zichtbaar is en meteen als het weer in beeld komt (`kantoorscherm/board.js:38-39`). De pagina laadt de schil (`kantoorscherm/board.html:5`). Niemand ziet hier een agenda, alleen de stand (`kantoorscherm/routes.mjs:131`).
- **Gegevens:** leest `aanwezig_zelf` en wat PRF-19 leest.
- **Toets:** `kantoorscherm/toets.mjs:177`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `teken`, `laad`, `kaart` | `kantoorscherm/board.js:21`, `kantoorscherm/board.js:10`, `kantoorscherm/board.js:19` |
| het veld `board` | `kantoorscherm/routes.mjs:136` |
| `STATISCH` voor `/board` | `server.mjs:1232` |
