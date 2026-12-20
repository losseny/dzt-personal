# SCH-36 Kennisartikelen offline bewaren

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per artikel van de kennisbank kan de gebruiker kiezen het op het toestel te bewaren, met zijn plaatjes. Zonder verbinding toont Learning de bewaarde artikelen. De knop zelf staat in Learning; de opslag staat hier.
- **Stand in v1:** achter de flag `portaal.offline` (beginwaarde `false`, `migraties/1194-portaal-offline.sql:6`). `/api/ik` geeft `portaal_offline: true` als die vlag aan staat en de gebruiker de eigenaar is, of `portaal.offline.team` aan staat, of `portaal.offline.account:<id>` aan staat (`server.mjs:664`); daarnaast moet de browser Cache-opslag hebben (`dzt-schil.js:247`). `[gecontroleerd]`.
- **Wie:** wie offline aan heeft op het toestel.
- **Schermen:** geen eigen scherm; `learning.js` roept `kennisMag`, `kennisZet`, `groteKopie`, `kennisBeeld` en `kennisVooraf` aan (bevestigd in `portaal/toets.mjs:426-439`).
- **Routes, functie of taak:** `GET /api/learningkennis` en `GET /api/learningkennisbeeld?b=<id>` (`dzt-schil.js:246`, `dzt-schil.js:270`, `dzt-schil.js:381`; module learning). `kennisZet` (`dzt-schil.js:365-373`), `kennisIn` (`dzt-schil.js:265-273`), `kennisUit` (`dzt-schil.js:274-277`), `kennisVers` (`dzt-schil.js:286-292`), `groteKopie` (`dzt-schil.js:334-344`), `kennisVooraf` (`dzt-schil.js:377-385`), `kennisBeeld` (`dzt-schil.js:387-396`).
- **Regels:** de artikelen staan in de Cache-opslag `dzt-kennis`, één stuk per artikel met zijn plaatjes; in `localStorage` staat alleen `dzt.off.kennis`, het moment van de laatste verversing (`dzt-schil.js:244-246`, `dzt-schil.js:282`). Bewaren, weghalen en verversen lopen na elkaar (`dzt-schil.js:261-262`). Alleen een plaatje met een geslaagd antwoord en een `content-type` dat met `image/` begint wordt bewaard (`dzt-schil.js:270-271`). `kennisZet` geeft `true`, `deels` (tekst wel, niet alle plaatjes) of `false`; kan het merkteken niet worden geschreven, dan wordt het artikel niet bewaard (`dzt-schil.js:370-371`). Komt de lijst van de server, dan worden bewaarde artikelen ververst en gaat een artikel dat niet meer in de lijst staat van het toestel; een lege lijst doet niets (`dzt-schil.js:286-290`). Een artikel telt ten hoogste 14 dagen (`dzt-schil.js:339`). `kennisVooraf` ververst op de achtergrond, ten hoogste eens per zes uur en alleen als er iets bewaard is; bij 403 of 404 gaat alles weg (`dzt-schil.js:379-383`). Een plaatje dat niet laadt komt uit de kopie als data-adres (`dzt-schil.js:391-394`). Het artikel wordt met `schoon` van de verboden velden ontdaan (`dzt-schil.js:268`).
- **Gegevens:** geen tabel. Cache-opslag `dzt-kennis`; `localStorage` `dzt.off.kennis`.
- **Toets:** `portaal/toets.mjs:232` en `portaal/toets.mjs:426-439`.
- **Zekerheid:** `[gecontroleerd]`; de knop in `learning.js` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `KENNIS`, `KPAD`, `KSTUK`, `KBEELD` | `dzt-schil.js:246` |
| `kennisZet`, `kennisIn`, `kennisUit` | `dzt-schil.js:365`, `dzt-schil.js:265`, `dzt-schil.js:274` |
| `kennisVers`, `kennisVooraf` | `dzt-schil.js:286`, `dzt-schil.js:377` |
| `groteKopie`, `kennisBeeld` | `dzt-schil.js:334`, `dzt-schil.js:387` |
