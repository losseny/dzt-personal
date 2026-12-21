# URN-46 De schakelaars van Uren zetten op de server

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script leest en zet de vlaggen van Uren: de assistent, de herinnering, de reisrij en offline.
- **Stand in v1:** aan; een script op de server, zelf niet achter een flag (`scripts/uren.mjs:21-26`, `scripts/uren.mjs:33-38`, `scripts/uren.mjs:64-70`, `scripts/uren.mjs:74-76`). `[gecontroleerd]`.
- **Wie:** wie op de server het script draait met de eigenaarsrol van de database (`scripts/uren.mjs:17`).
- **Schermen:** geen scherm; `npm run uren -- …` (`scripts/uren.mjs:1-13`). Command toont de standen alleen-lezen aan de eigenaar (`GET /api/schakelaars`, `server.mjs:680-683`).
- **Routes, functie of taak:** geen.
- **Regels:** `herinnering stand|aan|schaduw|uit` zet `uren.herinnering` en `uren.herinnering.schaduw` (`scripts/uren.mjs:21-26`); `reis stand|aan|team|uit` zet `uren.reisrij` en `uren.reisrij.team` (`scripts/uren.mjs:33-38`); `offline stand|aan|team|uit` zet `uren.offline` en `uren.offline.team` (`scripts/uren.mjs:64-70`); `stand|aan|uit` zet `uren.automatisch` (`scripts/uren.mjs:74-75`). Een sleutel die niet bestaat geeft een waarschuwing (`scripts/uren.mjs:19`).
- **Gegevens:** schrijft `feature_flag`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor regels 1-75; de laatste regels van het script zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script, `zetVlag` | `scripts/uren.mjs:14`, `scripts/uren.mjs:19` |
