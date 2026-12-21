# PUI-28 Alle pakbonnen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één lijst van alle pakbonnen, nieuwste eerst, met datum, klant, project, aantal regels en of hij getekend is.
- **Stand in v1:** achter de flag `werk` (false) (`pakbon/pakbon.mjs:90`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`, geen agent (`pakbon/pakbon.mjs:90`).
- **Schermen:** pagina `/pakbon` zonder project (`server.mjs:1227`, `pakbon/scherm.js:30-35`, `pakbon/scherm.js:85`), ook op `support.` en `projecten.` (`server.mjs:251`); link Alle pakbonnen vanaf een project (`pakbon/scherm.js:82`). Een regel van DZT Regels linkt naar `/pakbon#<project>` (`regels/kern.mjs:90`).
- **Routes, functie of taak:** `GET /api/pakbonnen` (`pakbon/pakbon.mjs:99-102`).
- **Regels:** hooguit 500 pakbonnen (`pakbon/pakbon.mjs:101`); het antwoord zegt of de lezer mag maken (`pakbon/pakbon.mjs:101`). Per pakbon een link naar de PDF, naar de getekende en de knop om te uploaden (`pakbon/scherm.js:25-28`).
- **Gegevens:** leest `pakbon`, `project`, `klant`.
- **Toets:** `pakbon/toets.mjs:64`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/pakbonnen'`, `LIJST` | `pakbon/pakbon.mjs:99`, `pakbon/pakbon.mjs:92` |
| `alles`, `lijst` | `pakbon/scherm.js:30`, `pakbon/scherm.js:25` |
