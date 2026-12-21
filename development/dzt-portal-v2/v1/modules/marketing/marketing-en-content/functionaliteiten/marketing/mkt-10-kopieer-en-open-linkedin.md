# MKT-10 Kopieer en open LinkedIn

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een post met akkoord kopieert de eigenaar de tekst naar het klembord en opent LinkedIn in een nieuw tabblad. Het portaal plaatst zelf niets.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** de eigenaar, bij status `akkoord` (`marketing/scherm.js:227`).
- **Schermen:** het blok Plaatsen op `/marketing#post/<id>` (`marketing/scherm.js:227-228`).
- **Routes, functie of taak:** geen route; `kopieer` in de browser (`marketing/scherm.js:208-211`).
- **Regels:** alleen het veld `tekst` gaat naar het klembord, niet het eerste comment en niet de notities (`marketing/scherm.js:209`). Daarna opent de deelpagina van LinkedIn (`marketing/scherm.js:209`). Lukt kopiëren niet, dan een melding om zelf te selecteren (`marketing/scherm.js:210`). De module heeft geen verzendweg naar LinkedIn (`marketing/routes.mjs:8-9`); de toets bewaakt dat er in de module geen aanroep naar LinkedIn staat (`marketing/toets.mjs:39`). Daarna zet de eigenaar de status zelf op gepubliceerd (MKT-08).
- **Gegevens:** geen.
- **Toets:** `marketing/toets.mjs:39`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kopieer` | `marketing/scherm.js:208` |
