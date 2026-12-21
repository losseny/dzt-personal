# PRV-25 Leren: een denkblok van 30 minuten inplannen

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een stuk een vrij half uur in de agenda voorstellen en op een klik vastzetten, met de titel "Nadenken: " en de titel van
  het stuk.
- **Stand in v1:** achter de flags `cc.groei` en `groei.leren` (beide false); zonder werkblok-koppeling 404 (`groei/leren.mjs:608`).
- **Wie:** de eigenaar.
- **Schermen:** Learning, de CEO-route (`learning.js:940-944`, module Learning).
- **Routes, functie of taak:** `GET /api/leren/:id/werkblok` (`groei/leren.mjs:607-610`) en `POST /api/leren/:id/werkblok`
  (`groei/leren.mjs:611-617`); de koppeling `werkblokVoorstel` en `zetWerkblok` uit `mail/planblok.mjs` (`server.mjs:1010-1011`, module
  Mail naar werk).
- **Regels:**
  - De duur is 30 minuten (`server.mjs:1010`).
  - POST vraagt een Idempotency-Key (uuid) (`groei/leren.mjs:613`); alleen een stuk dat al aan de beurt was (`groei/leren.mjs:614-615`).
  - Foutcodes van het planblok worden vaste zinnen (geen toestemming, geen plek, agenda onleesbaar, slot bezet, dag dicht, niet
    teruggelezen) (`groei/leren.mjs:523-526`).
- **Gegevens:** leest `personal_groei.leer_stuk`; de agenda en het blok via de module Mail naar werk.
- **Toets:** geen toets gevonden in `groei/toets.mjs`.
- **Zekerheid:** `[gecontroleerd]` voor de routes; wat het planblok in de agenda zet, is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/leren/:id/werkblok'`, `'POST /api/leren/:id/werkblok'` | `groei/leren.mjs:607`, `611` |
| `BLOKFOUT`, `metFout` | `groei/leren.mjs:523`, `526` |
| werkblok-koppeling | `server.mjs:1010` |
