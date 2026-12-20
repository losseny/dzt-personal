# SCH-23 Command één keer herladen bij een leeg scherm

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** start Command niet doordat één van zijn scripts niet laadde of oud uit een cache kwam, dan herlaadt de pagina zichzelf één keer.
- **Stand in v1:** aan; geen flag; alleen op de pagina die `/app.js` laadt (`dzt-schil.js:1382`). `[gecontroleerd]`.
- **Wie:** wie Command opent.
- **Schermen:** Command (`index.html`).
- **Routes, functie of taak:** geen route. `herlaadBijLeegScherm` bij het event `load` (`dzt-schil.js:1381-1388`).
- **Regels:** bestaan `toon` en `toonOffertes` als functie, dan wordt het merkteken `dzt-herlaad` uit `sessionStorage` gehaald; anders wordt het gezet en herlaadt de pagina, maar alleen als het merkteken er nog niet stond (`dzt-schil.js:1384-1385`). Zonder opslag wordt niet herladen (`dzt-schil.js:1386`).
- **Gegevens:** geen tabel; `sessionStorage` `dzt-herlaad`.
- **Toets:** `toets.mjs:3002-3003`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herlaadBijLeegScherm` | `dzt-schil.js:1381` |
