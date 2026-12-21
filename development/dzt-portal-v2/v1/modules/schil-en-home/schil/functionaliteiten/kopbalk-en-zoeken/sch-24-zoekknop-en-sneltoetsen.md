# SCH-24 De zoekknop en de sneltoetsen

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een vergrootglas in de kopbalk, de links naar `#zoek` en de toetsen Ctrl+K, Cmd+K en `/` openen allemaal hetzelfde zoekvenster.
- **Stand in v1:** aan, alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). `[gecontroleerd]`.
- **Wie:** wie niet de rol partner, marketing of klant heeft en het recht `werk.gebruiken` of `werk.eigen` heeft (`dzt-schil.js:982`).
- **Schermen:** `header.kop` en `.appbar` (of daarin `.ov-rechts`) van elke schil op het portaal (`dzt-schil.js:1285-1288`); `window.dztZoek` voor de zoekknop op Home (`dzt-schil.js:1279`).
- **Routes, functie of taak:** geen route. `zoekKnop` (`dzt-schil.js:1066-1074`), de klikluisteraar (`dzt-schil.js:1269-1273`), `naarVenster` (`dzt-schil.js:1276-1278`), de toetsluisteraar (`dzt-schil.js:1280-1283`).
- **Regels:** zonder recht wordt de knop verwijderd (`dzt-schil.js:1070`). Op `/werk` staat de knop niet in de kopbalk bij een scherm van ten hoogste 700 px breed (`dzt-schil.js:1070`). Een klik met Ctrl, Cmd, Shift of een andere muisknop opent het venster niet (`dzt-schil.js:1271`). Wie op `/werk#zoek` komt, krijgt `/werk#mijn` met het venster erover (`dzt-schil.js:1276-1277`). De toets `/` werkt niet terwijl de gebruiker in een veld typt (`dzt-schil.js:1281-1282`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden die de knop of de toetsen uitvoert (gezocht op `zoekVenster`); `zoek/toets.mjs` is niet gelezen.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `magZoeken` | `dzt-schil.js:982` |
| `zoekKnop` | `dzt-schil.js:1066` |
| `naarVenster`, `window.dztZoek` | `dzt-schil.js:1276`, `dzt-schil.js:1279` |
