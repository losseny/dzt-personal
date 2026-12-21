# KLA-34 De schakelaar van Nieuwe klant?

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script dat de stand van Nieuwe klant? toont of op aan, schaduw of uit zet, met het aantal signalen van dit moment.
- **Stand in v1:** aan als script, `npm run nieuweklant -- stand|aan|schaduw|uit` (`package.json:108`, `klanten/nieuw-schakelaar.mjs:1-3`). `[gecontroleerd]`.
- **Wie:** wie op de server de rol eigenaar van de database gebruikt (`klanten/nieuw-schakelaar.mjs:9`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `klanten/nieuw-schakelaar.mjs` (`klanten/nieuw-schakelaar.mjs:7-18`).
- **Regels:** alleen `stand`, `aan`, `schaduw` of `uit` (`klanten/nieuw-schakelaar.mjs:8`); `aan` zet `klant.signaal` aan en de schaduw uit, `schaduw` andersom, `uit` beide uit (`klanten/nieuw-schakelaar.mjs:12`); bestaat een flag niet, dan een melding en niets gezet (`klanten/nieuw-schakelaar.mjs:13`); daarna de stand en de telling per soort (`klanten/nieuw-schakelaar.mjs:15-17`).
- **Gegevens:** schrijft `feature_flag`; leest wat KLA-31 leest.
- **Toets:** `klanten/toets-nieuw.mjs:95` (uit = weg); het script zelf heeft geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `klanten/nieuw-schakelaar.mjs:7` |
| `signaalStand` | `klanten/nieuw.mjs:21` |
